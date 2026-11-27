import os
from collections.abc import Generator

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session


@pytest.fixture
def pg_session() -> Generator[Session]:
    """Session on a migrated PostgreSQL test database; every change is rolled back afterwards."""
    database_url = os.getenv("ELECTORAL_TEST_DATABASE_URL")
    if database_url is None:
        pytest.skip("Set ELECTORAL_TEST_DATABASE_URL to run PostgreSQL integration tests.")

    engine = create_engine(database_url)
    with engine.connect() as connection:
        transaction = connection.begin()
        # Code under test may commit; savepoints keep those commits inside the outer transaction.
        session = Session(bind=connection, join_transaction_mode="create_savepoint")
        try:
            yield session
        finally:
            session.close()
            transaction.rollback()
    engine.dispose()
