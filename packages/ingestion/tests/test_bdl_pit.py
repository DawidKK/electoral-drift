import csv
import hashlib
from pathlib import Path

import pytest
from electoral_ingestion.bdl_pit import (
    RAW_COLUMNS,
    bdl_unit_id_to_teryt,
    download_bdl_pit_raw,
    transform_bdl_pit_raw_to_processed,
)


def fake_pages(*pages: list[dict[str, object]]):
    total = sum(len(page) for page in pages)
    requested: list[int] = []

    def fetch(page: int) -> dict[str, object]:
        requested.append(page)
        return {"totalRecords": total, "results": pages[page] if page < len(pages) else []}

    return fetch, requested


def test_unit_id_maps_to_teryt() -> None:
    assert bdl_unit_id_to_teryt("030210564011") == "0264011"
    assert bdl_unit_id_to_teryt("061813321022") == "1821022"


def test_unit_id_rejects_malformed_codes() -> None:
    with pytest.raises(ValueError, match="12 digits"):
        bdl_unit_id_to_teryt("0264011")


def test_download_writes_all_pages_sorted_and_keeps_missing_values(tmp_path) -> None:
    fetch, requested = fake_pages(
        [
            {
                "id": "061813321022",
                "name": "Cisna",
                "values": [{"year": "2011", "val": 900.5}, {"year": "2010", "val": None}],
            }
        ],
        [{"id": "030210564011", "name": "Wrocław", "values": [{"year": "2010", "val": 1200}]}],
    )
    output = tmp_path / "raw" / "pit.csv"

    summary = download_bdl_pit_raw(output, range(2010, 2012), fetch_page=fetch)

    with output.open(encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))
    assert requested == [0, 1]
    assert summary.units_written == 2
    assert summary.rows_written == 3
    assert [(row["teryt_code"], row["year"], row["value"]) for row in rows] == [
        ("0264011", "2010", "1200"),
        ("1821022", "2010", ""),
        ("1821022", "2011", "900.5"),
    ]


def test_download_without_values_fails_and_writes_nothing(tmp_path) -> None:
    fetch, _ = fake_pages([])
    output = tmp_path / "pit.csv"

    with pytest.raises(ValueError, match="no values"):
        download_bdl_pit_raw(output, range(2010, 2012), fetch_page=fetch)
    assert not output.exists()


def write_raw(path: Path, rows: list[tuple[str, str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=RAW_COLUMNS)
        writer.writeheader()
        for teryt_code, year, value in rows:
            writer.writerow(
                {
                    "bdl_unit_id": "000000000000",
                    "teryt_code": teryt_code,
                    "name": "test",
                    "year": year,
                    "value": value,
                }
            )


def write_terc(path: Path, snapshot_date: str, codes: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["WOJ;POW;GMI;RODZ;NAZWA;NAZWA_DOD;STAN_NA"]
    lines += [f"{c[:2]};{c[2:4]};{c[4:6]};{c[6]};Gmina;gmina;{snapshot_date}" for c in codes]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_processed_keeps_whole_municipalities_and_skips_gaps(tmp_path: Path) -> None:
    raw = tmp_path / "raw.csv"
    write_raw(
        raw,
        [
            ("0201011", "2014", "517.74"),
            ("0201044", "2014", "0.0"),  # urban part of a municipality
            ("1465028", "2014", "0.0"),  # Warsaw district
            ("0221011", "2014", "0.0"),  # source gap reported as zero
            ("0201022", "2014", ""),
            ("0201011", "2013", "480.00"),  # outside the requested years
        ],
    )
    write_terc(tmp_path / "terc" / "2014-01-01.csv", "2014-01-01", ["0201011", "0201022"])
    output = tmp_path / "processed.csv"

    summary = transform_bdl_pit_raw_to_processed(
        raw, output, tmp_path / "terc", years=range(2014, 2015)
    )

    with output.open(encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))
    assert rows == [
        {
            "teryt_code": "0201011",
            "year": "2014",
            "value": "517.74",
            "source_file_sha256": hashlib.sha256(raw.read_bytes()).hexdigest(),
        }
    ]
    assert summary.non_municipality_rows_skipped == 2
    assert summary.missing_values_skipped == 2
    assert summary.years_skipped == 1


def test_processed_rejects_code_missing_from_terc(tmp_path: Path) -> None:
    raw = tmp_path / "raw.csv"
    write_raw(raw, [("0201011", "2014", "517.74")])
    write_terc(tmp_path / "terc" / "2014-01-01.csv", "2014-01-01", ["0201022"])

    with pytest.raises(ValueError, match="missing from TERC 2014-01-01"):
        transform_bdl_pit_raw_to_processed(raw, tmp_path / "out.csv", tmp_path / "terc")


def test_processed_fails_without_snapshot_for_a_kept_year(tmp_path: Path) -> None:
    raw = tmp_path / "raw.csv"
    write_raw(raw, [("0201011", "2010", "300.00")])

    with pytest.raises(ValueError, match="Missing historical TERC snapshot"):
        transform_bdl_pit_raw_to_processed(raw, tmp_path / "out.csv", tmp_path / "terc")
