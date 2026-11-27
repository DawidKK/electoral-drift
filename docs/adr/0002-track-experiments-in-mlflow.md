---
status: accepted
---

# Track experiments in MLflow, publish selected runs to the `ml` schema

Every training run of `packages/ml` is logged to a local MLflow tracking server: model parameters, feature-construction rules, training and test elections, a hash of the modeling dataset, the git commit, metrics of the model and of its historical baselines, and artifacts such as the fitted model and plots. MLflow is the complete, append-only history of experiments, including discarded ones. The `ml` schema in `electoral_db` (`ml.model_runs`, `ml.predictions`) holds only runs deliberately published for the API and dashboard; each published run records the `mlflow_run_id` it came from. MLflow runs in Docker Compose with its backend store in a separate `mlflow` PostgreSQL database in the same server, never inside `electoral_db`, so Alembic and the application schema stay unaware of MLflow tables; artifacts live in a Docker volume served by the MLflow server. We chose this over storing experiments only in `ml.model_runs` because comparing many runs, keeping artifacts, and reproducing an old run need tooling the application schema should not grow into, and over SQLite or a file store so experiment history uses the same local PostgreSQL as the rest of the project.
