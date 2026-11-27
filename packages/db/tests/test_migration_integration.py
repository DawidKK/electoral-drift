import os
from datetime import date

import pytest
from electoral_db.models import Election
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

TEST_DATABASE_URL = os.getenv("ELECTORAL_TEST_DATABASE_URL")


def test_required_schemas_exist_when_migrated() -> None:
    if TEST_DATABASE_URL is None:
        pytest.skip(
            "Set ELECTORAL_TEST_DATABASE_URL to run PostgreSQL migration integration tests."
        )

    engine = create_engine(TEST_DATABASE_URL)
    try:
        with engine.connect() as connection:
            schemas = set(
                connection.execute(
                    text(
                        """
                        SELECT schema_name
                        FROM information_schema.schemata
                        WHERE schema_name IN ('raw', 'core', 'analytics', 'ml')
                        """
                    )
                ).scalars()
            )
    except SQLAlchemyError as exc:
        pytest.fail(f"Could not inspect test database: {exc}")

    assert schemas == {"raw", "core", "analytics", "ml"}


def test_election_identity_is_unique(pg_session: Session) -> None:
    def add_election(description: str) -> None:
        pg_session.add(
            Election(
                election_date=date(2099, 10, 15),
                election_year=2099,
                election_type="parliamentary",
                round=1,
                description=description,
            )
        )
        pg_session.flush()

    add_election("Sejm 2099")

    # A different description must not create a second record of the same election event.
    with pytest.raises(IntegrityError):
        add_election("Sejm RP 2099")
