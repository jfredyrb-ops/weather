CREATE TABLE IF NOT EXISTS weather_raw (
    id          SERIAL PRIMARY KEY,
    city        VARCHAR(100),
    fetch_date  DATE,
    temp_max    NUMERIC(5,2),
    temp_min    NUMERIC(5,2),
    rain_mm     NUMERIC(6,2),
    wind_max    NUMERIC(6,2),
    loaded_at   TIMESTAMP DEFAULT NOW()
);

