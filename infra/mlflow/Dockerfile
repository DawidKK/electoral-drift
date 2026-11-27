FROM ghcr.io/mlflow/mlflow:v3.18.0

# The official image has no PostgreSQL driver; MLflow 3 uses psycopg 3, like the project.
RUN pip install --no-cache-dir "psycopg[binary]==3.3.4"

COPY start_server.py /usr/local/bin/start_server.py

CMD ["python", "/usr/local/bin/start_server.py"]
