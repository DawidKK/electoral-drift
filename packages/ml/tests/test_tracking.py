from collections.abc import Generator

import mlflow
import pytest
from electoral_ml.tracking import DEFAULT_TRACKING_URI, configure_tracking


@pytest.fixture(autouse=True)
def restore_tracking_uri() -> Generator[None]:
    previous = mlflow.get_tracking_uri()
    yield
    mlflow.set_tracking_uri(previous)


def test_defaults_to_local_compose_server(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("MLFLOW_TRACKING_URI", raising=False)

    assert configure_tracking() == DEFAULT_TRACKING_URI == "http://127.0.0.1:5001"
    assert mlflow.get_tracking_uri() == DEFAULT_TRACKING_URI


def test_standard_environment_variable_overrides_default(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("MLFLOW_TRACKING_URI", "http://mlflow.example:5000")

    assert configure_tracking() == "http://mlflow.example:5000"
    assert mlflow.get_tracking_uri() == "http://mlflow.example:5000"
