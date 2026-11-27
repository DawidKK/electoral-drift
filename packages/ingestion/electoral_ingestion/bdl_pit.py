import csv
import hashlib
import json
import time
import urllib.parse
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Any

from electoral_ingestion.terc import (
    WHOLE_MUNICIPALITY_TYPES,
    TercRegion,
    is_in_annual_terc_snapshot,
)

# GUS/BDL P2627 "Dochody na 1 mieszkańca": municipality share in PIT, PLN per resident,
# all municipalities including cities with county rights.
PIT_VARIABLE_ID = 149128
BDL_API_URL = "https://bdl.stat.gov.pl/api/v1"
MUNICIPALITY_LEVEL = 6
PAGE_SIZE = 100
RAW_COLUMNS = ("bdl_unit_id", "teryt_code", "name", "year", "value")

PROCESSED_COLUMNS = ("teryt_code", "year", "value", "source_file_sha256")

FetchPage = Callable[[int], dict[str, Any]]


@dataclass(frozen=True)
class BdlPitDownloadSummary:
    """Counts produced by one BDL API download."""

    pages_fetched: int
    units_written: int
    rows_written: int
    output_path: Path


def bdl_unit_id_to_teryt(unit_id: str) -> str:
    """Map a 12-digit BDL municipality unit ID to its 7-digit TERC code.

    BDL encodes the voivodeship at positions 3-4 and county, municipality and type at 8-12,
    for example `030210564011` -> `0264011` (Wrocław).
    """
    if len(unit_id) != 12 or not unit_id.isdigit():
        raise ValueError(f"BDL unit ID must contain exactly 12 digits: {unit_id!r}.")
    return unit_id[2:4] + unit_id[7:12]


def download_bdl_pit_raw(
    output_path: Path,
    years: range,
    fetch_page: FetchPage | None = None,
) -> BdlPitDownloadSummary:
    """Download PIT per resident for every BDL municipality unit into one long raw CSV.

    The raw file keeps every level-6 unit, including urban and rural parts of urban-rural
    municipalities; filtering belongs to the processed step, as for P2670.
    """
    fetch = fetch_page or _api_page_fetcher(years)

    # Fetch every page before writing, so a failed download never leaves a partial raw file.
    units: list[dict[str, Any]] = []
    pages = 0
    while True:
        page = fetch(pages)
        pages += 1
        results = page.get("results") or []
        units.extend(results)
        if not results or len(units) >= int(page.get("totalRecords", 0)):
            break

    rows: list[dict[str, str]] = []
    for unit in units:
        teryt_code = bdl_unit_id_to_teryt(unit["id"])
        for value in unit.get("values") or []:
            rows.append(
                {
                    "bdl_unit_id": unit["id"],
                    "teryt_code": teryt_code,
                    "name": unit["name"],
                    "year": str(value["year"]),
                    # Missing values stay empty; they are never replaced with zero.
                    "value": "" if value.get("val") is None else str(value["val"]),
                }
            )
    if not rows:
        raise ValueError(f"BDL returned no values for variable {PIT_VARIABLE_ID}.")

    # Stable ordering keeps the raw file and its SHA-256 identical across repeated downloads.
    rows.sort(key=lambda row: (row["bdl_unit_id"], row["year"]))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=RAW_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    return BdlPitDownloadSummary(
        pages_fetched=pages,
        units_written=len({row["bdl_unit_id"] for row in rows}),
        rows_written=len(rows),
        output_path=output_path,
    )


@dataclass(frozen=True)
class BdlPitProcessedSummary:
    """Counts produced while validating raw PIT values against historical TERC."""

    observations_written: int
    non_municipality_rows_skipped: int
    years_skipped: int
    missing_values_skipped: int
    snapshots_read: int
    source_file_sha256: str
    output_path: Path


def transform_bdl_pit_raw_to_processed(
    raw_path: Path,
    output_path: Path,
    terc_dir: Path,
    years: range | None = None,
) -> BdlPitProcessedSummary:
    """Keep whole-municipality PIT values that match the TERC snapshot of their year.

    `years` limits the output to years with TERC snapshots; rows of other years are counted and
    skipped. Every kept year must have its snapshot, so a missing file fails the whole batch.
    """
    source_hash = hashlib.sha256(raw_path.read_bytes()).hexdigest()
    with raw_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None or set(RAW_COLUMNS).difference(reader.fieldnames):
            raise ValueError(f"{raw_path} must contain the columns {', '.join(RAW_COLUMNS)}.")
        raw_rows = list(reader)

    observations: list[dict[str, str]] = []
    seen: set[tuple[str, int]] = set()
    snapshots: dict[str, dict[str, TercRegion]] = {}
    non_municipality = years_skipped = missing = 0
    for row_number, row in enumerate(raw_rows, 2):
        # Geography and year filters come first; parts of municipalities and Warsaw districts
        # are not whole municipalities, and BDL reports them as zero.
        teryt_code = row["teryt_code"]
        if teryt_code[-1] not in WHOLE_MUNICIPALITY_TYPES:
            non_municipality += 1
            continue
        year = int(row["year"])
        if years is not None and year not in years:
            years_skipped += 1
            continue

        # No municipality collects zero PIT: a zero is a source gap (Boguszów-Gorce 2019),
        # so it is skipped like an empty value instead of being stored as a fact.
        if row["value"] == "" or Decimal(row["value"]) == 0:
            missing += 1
            continue
        value = Decimal(row["value"])
        if value < 0:
            raise ValueError(f"{raw_path}:{row_number}: negative PIT value {value}.")

        key = (teryt_code, year)
        if key in seen:
            raise ValueError(f"{raw_path}:{row_number}: duplicate observation for {key}.")
        seen.add(key)
        if not is_in_annual_terc_snapshot(teryt_code, year, terc_dir, snapshots):
            raise ValueError(
                f"{raw_path}:{row_number}: {teryt_code} is missing from TERC {year}-01-01."
            )
        observations.append(
            {
                "teryt_code": teryt_code,
                "year": str(year),
                "value": str(value),
                "source_file_sha256": source_hash,
            }
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=PROCESSED_COLUMNS)
        writer.writeheader()
        writer.writerows(observations)

    return BdlPitProcessedSummary(
        observations_written=len(observations),
        non_municipality_rows_skipped=non_municipality,
        years_skipped=years_skipped,
        missing_values_skipped=missing,
        snapshots_read=len(snapshots),
        source_file_sha256=source_hash,
        output_path=output_path,
    )


def _api_page_fetcher(years: range) -> FetchPage:
    def fetch(page: int) -> dict[str, Any]:
        query = urllib.parse.urlencode(
            [
                ("format", "json"),
                ("lang", "pl"),
                ("unit-level", MUNICIPALITY_LEVEL),
                ("page-size", PAGE_SIZE),
                ("page", page),
                *(("year", year) for year in years),
            ]
        )
        request = urllib.request.Request(
            f"{BDL_API_URL}/data/by-variable/{PIT_VARIABLE_ID}?{query}",
            headers={"User-Agent": "bdl-client"},
        )
        # shortcut: fixed pause, no retry; anonymous limits (~10k requests/week) far exceed
        # the ~45 pages needed. Add retry with backoff if downloads start hitting HTTP 429.
        time.sleep(0.5)
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)

    return fetch
