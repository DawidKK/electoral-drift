"""Create the MLflow tracking database if needed, then replace this process with the server.

PostgreSQL init scripts run only on an empty data volume, so an existing local database would
never get the `mlflow` database; checking on every start covers both cases.
"""

import os
import time

import psycopg
from psycopg import sql

HOST = os.environ["POSTGRES_HOST"]
USER = os.environ["POSTGRES_USER"]
PASSWORD = os.environ["POSTGRES_PASSWORD"]
DATABASE = os.environ["MLFLOW_DATABASE"]


def ensure_database() -> None:
    connection = None
    # `depends_on: service_healthy` normally makes this immediate; retries cover restarts.
    for _ in range(30):
        try:
            # autocommit: CREATE DATABASE cannot run inside a transaction.
            connection = psycopg.connect(
                host=HOST, user=USER, password=PASSWORD, dbname="postgres", autocommit=True
            )
            break
        except psycopg.OperationalError:
            time.sleep(1)
    if connection is None:
        raise SystemExit("PostgreSQL is not reachable; cannot prepare the MLflow database.")

    with connection.cursor() as cursor:
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DATABASE,))
        if cursor.fetchone() is None:
            cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DATABASE)))
            print(f"Created database {DATABASE}.", flush=True)
    connection.close()


def main() -> None:
    ensure_database()
    # exec keeps the server as PID 1, so `docker compose stop` reaches it directly.
    os.execvp(
        "mlflow",
        [
            "mlflow",
            "server",
            "--host",
            "0.0.0.0",
            "--port",
            "5000",
            "--backend-store-uri",
            f"postgresql://{USER}:{PASSWORD}@{HOST}:5432/{DATABASE}",
            "--artifacts-destination",
            "/mlartifacts",
        ],
    )


if __name__ == "__main__":
    main()
