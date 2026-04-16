from datetime import datetime, timedelta
import airflow
from airflow import DAG
from airflow.operators.python import PythonOperator

# These will now work automatically because in Docker PYTHONPATH
from extract import fetch_weather
from transform import transform_weather
from load import load_to_postgres


CITIES = [
    {"name": "Bogotá",      "lat": 4.711,  "lon": -74.072},
    {"name": "Mexico City", "lat": 19.432, "lon": -99.133},
    {"name": "São Paulo",   "lat": -23.55, "lon": -46.633},
    {"name": "Melbourne",   "lat": -37.813, "lon": 144.963},
    {"name": "Tokyo",       "lat": 35.689,  "lon": 139.692},
    {"name": "Punta Cana",   "lat": 20.068, "lon": -68.991},
    {"name": "Lima",        "lat": -37.813, "lon": 144.963},
]


def run_etl(**context):
    date = context["ds"]   # Airflow passes the run date automatically
    for city in CITIES:
        raw = fetch_weather(city["name"], city["lat"], city["lon"], date, date)
        df = transform_weather(raw)
        load_to_postgres(df)


default_args = {
    "owner": "you",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="weather_etl",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["portfolio", "etl", "weather"],
) as dag:

    etl_task = PythonOperator(
        task_id="extract_transform_load",
        python_callable=run_etl,
        provide_context=True,
    )
