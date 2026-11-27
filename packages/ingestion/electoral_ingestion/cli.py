import argparse
from pathlib import Path

from electoral_db.session import SessionLocal

from electoral_ingestion.bdl_pit import download_bdl_pit_raw, transform_bdl_pit_raw_to_processed
from electoral_ingestion.bdl_unemployment import (
    transform_bdl_unemployment_interim_to_processed,
    transform_bdl_unemployment_raw_to_interim,
)
from electoral_ingestion.elections import import_election_results, load_election_results_csv
from electoral_ingestion.regions import import_regions, load_regions_csv
from electoral_ingestion.sejm_interim import transform_sejm_raw_to_interim
from electoral_ingestion.sejm_processed import transform_sejm_interim_to_processed
from electoral_ingestion.socioeconomic import (
    MUNICIPALITY_PIT_SHARE_PER_RESIDENT,
    REGISTERED_UNEMPLOYMENT_SHARE,
    SocioeconomicVariableDefinition,
    import_socioeconomic_observations,
    load_socioeconomic_observations_csv,
)
from electoral_ingestion.terc_regions import build_historical_region_dictionary


def import_regions_command() -> None:
    """Command-line entry point for loading region rows from CSV into PostgreSQL."""

    parser = argparse.ArgumentParser(description="Import region records into core.regions.")
    parser.add_argument("csv_path", type=Path, help="Path to a UTF-8 CSV file with region rows.")
    args = parser.parse_args()

    # The CLI creates one database session for one import run and closes it afterwards.
    with SessionLocal() as session:
        rows = load_regions_csv(args.csv_path)
        summary = import_regions(session, rows)

    print(
        "Imported regions: "
        f"{summary.created} created, {summary.updated} updated, "
        f"{summary.unchanged} unchanged."
    )


def import_elections_command() -> None:
    """Command-line entry point for loading election result rows from CSV."""

    parser = argparse.ArgumentParser(description="Import election result records.")
    parser.add_argument("csv_path", type=Path, help="Path to a UTF-8 CSV file with result rows.")
    args = parser.parse_args()

    # One import run gets one database session and commits all rows at the end.
    with SessionLocal() as session:
        rows = load_election_results_csv(args.csv_path)
        summary = import_election_results(session, rows)

    print(
        "Imported election results: "
        f"{summary.elections_created} elections created, "
        f"{summary.committees_created} committees created, "
        f"{summary.results_created} results created, "
        f"{summary.results_updated} results updated, "
        f"{summary.results_unchanged} results unchanged."
    )


def transform_sejm_interim_command() -> None:
    """Command-line entry point for normalizing a raw PKW Sejm CSV."""

    parser = argparse.ArgumentParser(
        description="Transform a supported raw PKW Sejm CSV into interim CSV files."
    )
    parser.add_argument("raw_path", type=Path, help="Path to a raw 2015, 2019, or 2023 CSV.")
    parser.add_argument("output_dir", type=Path, help="Directory for the two interim CSV files.")
    args = parser.parse_args()

    summary = transform_sejm_raw_to_interim(args.raw_path, args.output_dir)
    print(
        f"Transformed Sejm {summary.year}: "
        f"{summary.municipalities_written} municipalities, "
        f"{summary.committee_results_written} committee results, "
        f"{summary.rows_without_teryt_skipped} rows without TERYT skipped, "
        f"{summary.special_rows_skipped} foreign or ship rows skipped. "
        f"Files: {summary.totals_path}, {summary.committee_results_path}."
    )


def transform_sejm_processed_command() -> None:
    """Command-line entry point for building importer-ready Sejm CSVs."""

    parser = argparse.ArgumentParser(
        description="Transform Sejm interim CSV files into importer-ready processed files."
    )
    parser.add_argument("interim_dir", type=Path, help="Directory with paired interim CSV files.")
    parser.add_argument("output_dir", type=Path, help="Directory for processed election results.")
    parser.add_argument("terc_dir", type=Path, help="Directory with historical TERC CSV files.")
    args = parser.parse_args()

    summary = transform_sejm_interim_to_processed(args.interim_dir, args.output_dir, args.terc_dir)
    print(
        f"Processed {summary.elections_processed} Sejm elections: "
        f"{summary.results_written} results and {summary.regions_written} regions. "
        f"Regions: {summary.regions_path}."
    )


def transform_bdl_unemployment_interim_command() -> None:
    """CLI entry point for normalizing the wide GUS/BDL P2670 export."""

    parser = argparse.ArgumentParser(
        description="Transform a raw GUS/BDL P2670 CSV into long interim observations."
    )
    parser.add_argument("raw_path", type=Path, help="Path to the raw semicolon-separated CSV.")
    parser.add_argument("output_path", type=Path, help="Path for the long interim CSV.")
    args = parser.parse_args()

    summary = transform_bdl_unemployment_raw_to_interim(args.raw_path, args.output_path)
    print(
        f"Transformed BDL P2670: {summary.observations_written} observations; "
        f"skipped {summary.aggregate_rows_skipped} aggregate rows, "
        f"{summary.subdivision_rows_skipped} subdivision rows, and "
        f"{summary.empty_values_skipped} empty values. Output: {summary.output_path}."
    )


def transform_bdl_unemployment_processed_command() -> None:
    """CLI entry point for validating P2670 observations against historical TERC."""

    parser = argparse.ArgumentParser(
        description="Validate long GUS/BDL P2670 observations against annual TERC snapshots."
    )
    parser.add_argument("interim_path", type=Path, help="Path to the long interim CSV.")
    parser.add_argument("output_path", type=Path, help="Path for importer-ready observations.")
    parser.add_argument("terc_dir", type=Path, help="Directory with annual TERC snapshots.")
    args = parser.parse_args()

    summary = transform_bdl_unemployment_interim_to_processed(
        args.interim_path, args.output_path, args.terc_dir
    )
    print(
        f"Processed BDL P2670: {summary.observations_written} observations validated "
        f"against {summary.snapshots_read} snapshots. Output: {summary.output_path}."
    )


def transform_terc_regions_command() -> None:
    """CLI entry point for building the shared historical region dictionary."""

    parser = argparse.ArgumentParser(
        description="Build an importer-ready historical region dictionary from TERC snapshots."
    )
    parser.add_argument("terc_dir", type=Path, help="Directory with annual TERC snapshots.")
    parser.add_argument("output_path", type=Path, help="Path for the shared regions CSV.")
    args = parser.parse_args()

    summary = build_historical_region_dictionary(args.terc_dir, args.output_path)
    print(
        f"Built historical regions from {summary.snapshots_read} snapshots: "
        f"{summary.regions_written} regions. Output: {summary.output_path}."
    )


def import_bdl_unemployment_command() -> None:
    """CLI entry point for importing validated P2670 observations into PostgreSQL."""

    parser = argparse.ArgumentParser(
        description="Import validated GUS/BDL P2670 observations into core tables."
    )
    parser.add_argument("csv_path", type=Path, help="Path to the processed P2670 CSV.")
    args = parser.parse_args()
    _import_socioeconomic_csv(args.csv_path, REGISTERED_UNEMPLOYMENT_SHARE, "BDL P2670")


def transform_bdl_pit_processed_command() -> None:
    """CLI entry point for validating raw BDL PIT values against annual TERC snapshots."""

    parser = argparse.ArgumentParser(
        description="Validate raw GUS/BDL PIT per resident against annual TERC snapshots."
    )
    parser.add_argument("raw_path", type=Path, help="Path to the raw PIT CSV.")
    parser.add_argument("output_path", type=Path, help="Path for importer-ready observations.")
    parser.add_argument("terc_dir", type=Path, help="Directory with annual TERC snapshots.")
    parser.add_argument("--from-year", type=int, help="First year to keep (default: all).")
    parser.add_argument("--to-year", type=int, help="Last year to keep (default: all).")
    args = parser.parse_args()
    years = None
    if args.from_year is not None or args.to_year is not None:
        years = range(args.from_year or 0, (args.to_year or 9999) + 1)

    summary = transform_bdl_pit_raw_to_processed(
        args.raw_path, args.output_path, args.terc_dir, years
    )
    print(
        f"Processed BDL PIT: {summary.observations_written} observations validated against "
        f"{summary.snapshots_read} snapshots; skipped {summary.non_municipality_rows_skipped} "
        f"non-municipality rows, {summary.years_skipped} rows outside the year range, and "
        f"{summary.missing_values_skipped} missing or zero values. Output: {summary.output_path}."
    )


def import_bdl_pit_command() -> None:
    """CLI entry point for importing validated PIT per resident into PostgreSQL."""

    parser = argparse.ArgumentParser(
        description="Import validated GUS/BDL PIT per resident into core tables."
    )
    parser.add_argument("csv_path", type=Path, help="Path to the processed PIT CSV.")
    args = parser.parse_args()
    _import_socioeconomic_csv(args.csv_path, MUNICIPALITY_PIT_SHARE_PER_RESIDENT, "BDL PIT")


def _import_socioeconomic_csv(
    csv_path: Path, definition: SocioeconomicVariableDefinition, label: str
) -> None:
    with SessionLocal() as session:
        rows = load_socioeconomic_observations_csv(csv_path)
        summary = import_socioeconomic_observations(session, rows, definition)

    print(
        f"Imported {label}: "
        f"variable {'created' if summary.variable_created else 'unchanged'}, "
        f"source {'created' if summary.source_created else 'unchanged'}, "
        f"{summary.observations_created} observations created, "
        f"{summary.observations_unchanged} unchanged."
    )


def download_bdl_pit_command() -> None:
    """CLI entry point for downloading GUS/BDL PIT per resident through the BDL API."""

    parser = argparse.ArgumentParser(
        description="Download GUS/BDL municipality PIT share per resident into a raw CSV."
    )
    parser.add_argument("output_path", type=Path, help="Path for the raw long CSV.")
    parser.add_argument("--from-year", type=int, default=2010, help="First year (default 2010).")
    parser.add_argument("--to-year", type=int, default=2025, help="Last year (default 2025).")
    args = parser.parse_args()
    if args.from_year > args.to_year:
        parser.error("--from-year must not be later than --to-year.")

    summary = download_bdl_pit_raw(args.output_path, range(args.from_year, args.to_year + 1))
    print(
        f"Downloaded BDL PIT per resident: {summary.rows_written} values for "
        f"{summary.units_written} units in {summary.pages_fetched} pages. "
        f"Output: {summary.output_path}."
    )
