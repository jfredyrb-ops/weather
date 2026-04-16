# Weather ETL Pipeline — Portfolio Project

## Overview

This repository demonstrates a complete ETL pipeline built with Python, PostgreSQL, and Apache Airflow. It extracts weather data, transforms and loads it into Postgres, and is scheduled as an Airflow DAG — a compact, production-like example for a data engineering portfolio.

## Tech stack
- Python 3.10+
- PostgreSQL
- Apache Airflow
- Docker / docker-compose (for orchestration)

## Features
- Modular ETL: `extract.py`, `transform.py`, `load.py` in the `etl/` folder
- Airflow scheduling via `dags/weather_dag.py`
- Postgres initialization and SQL DDL in `sql/create_tables.sql`
- Docker Compose for local orchestration (`docker-compose.yml`)

## Architecture

1. Airflow DAG (`dags/weather_dag.py`) triggers the pipeline on schedule.
2. `etl/extract.py` fetches raw weather data from a source (example/http API or local sample).
3. `etl/transform.py` normalizes and prepares data for storage.
4. `etl/load.py` writes processed records into PostgreSQL tables.

## Quickstart — Local (recommended)

Prerequisites: Docker, Docker Compose, Python 3.10+ (for local virtualenv usage).

1) Start services with Docker Compose (this will bring up Postgres and Airflow services if configured):

```
docker-compose up --build
```

2) (Optional) Activate the Python venv and install dependencies locally:

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3) Initialize Postgres schema (run SQL in `sql/create_tables.sql`) or allow the project scripts to create tables on first run. Example using `psql`:

```
psql -h localhost -p 5432 -U <your_user> -d <your_db> -f sql/create_tables.sql
```

4) Trigger the Airflow DAG from the Airflow UI or CLI. If using the included `docker-compose.yml`, open the Airflow webserver (usually at `http://localhost:8080`) and trigger the `weather_dag`.

## Running ETL scripts manually

To run the pipeline scripts manually (for debugging), activate the virtualenv and run:

```
python etl/extract.py
python etl/transform.py
python etl/load.py
```

Or call an orchestration script / module if present.

## Files of interest
- `etl/` — ETL modules (`extract.py`, `transform.py`, `load.py`)
- `dags/weather_dag.py` — Airflow DAG and scheduling
- `sql/create_tables.sql` — DDL for Postgres tables
- `docker-compose.yml` — Compose file for Postgres + Airflow (local orchestration)

## Configuration
- Database connection details and Airflow variables should be provided via environment variables or the `docker-compose.yml` service definitions.
- Update credentials in the Airflow connections UI or in environment variables used by your services.

## Tests & Validation
- There are no automated tests included by default; consider adding unit tests for each ETL module and an integration test that runs the pipeline end-to-end against a test database.

## Next enhancements (portfolio-friendly)
- Add automated unit tests and CI workflow
- Add data quality checks and logging/metrics
- Add Dockerized reproducible examples for production-like testing
- Add example visualization or analytics notebook that queries the loaded Postgres data

## Clone repository

Clone this repo to your local machine:

```
git clone <repo_url>
cd weather
```

## Environment variables

Provide configuration via environment variables (or a .env file loaded by Docker Compose / Airflow). Common variables used by the project:

- `POSTGRES_HOST` — Postgres host (default: `localhost` or service name in compose)
- `POSTGRES_PORT` — Postgres port (default: `5432`)
- `POSTGRES_DB` — Database name
- `POSTGRES_USER` — Database user
- `POSTGRES_PASSWORD` — Database password
- `AIRFLOW__CORE__SQL_ALCHEMY_CONN` — Airflow connection string (if not using separate connection UI)
- `WEATHER_API_KEY` — (Optional) API key for external weather data provider

You can create a `.env` file and reference it in `docker-compose.yml`, or export variables in your shell before running.

Example `.env`:

```
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=weather_db
POSTGRES_USER=weather_user
POSTGRES_PASSWORD=change_me
WEATHER_API_KEY=your_api_key_here
```

## Project structure

Top-level layout:

```
.
├── dags/
│   └── weather_dag.py         # Airflow DAG for scheduling pipeline
├── etl/
│   ├── extract.py             # Extract data from API / source
│   ├── transform.py           # Transform / clean data
│   └── load.py                # Load data into Postgres
├── sql/
│   └── create_tables.sql      # Postgres DDL and schema
├── docker-compose.yml        # Local orchestration for Airflow + Postgres
├── requirements.txt          # Python dependencies
└── README.MD                 # Project documentation (this file)
```



