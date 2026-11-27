import os

import mlflow

# The Docker Compose `mlflow` service; without this MLflow would silently fall back to SQLite.
DEFAULT_TRACKING_URI = "http://127.0.0.1:5001"


def configure_tracking() -> str:
    """Point MLflow at the project tracking server and return the URI in use.

    The standard `MLFLOW_TRACKING_URI` variable overrides the local default.
    """
    tracking_uri = os.getenv("MLFLOW_TRACKING_URI", DEFAULT_TRACKING_URI)
    mlflow.set_tracking_uri(tracking_uri)
    return tracking_uri
