import psycopg2
import pandas as pd
import os

DB_CONFIG = {
    "host": "postgres",   # Docker service name — resolves inside the network
    "database": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD"),
    "port": int(os.getenv("DB_PORT", 5432))
}


def load_to_postgres(df: pd.DataFrame):
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO weather_raw (city, fetch_date, temp_max, temp_min, rain_mm, wind_max)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT DO NOTHING
        """, (
            str(row.city),
            row.fetch_date,
            float(row.temp_max),  # Convert numpy float to python float
            float(row.temp_min),
            float(row.rain_mm),
            float(row.wind_max)
        ))
    conn.commit()
    cursor.close()
    conn.close()
