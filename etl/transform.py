import pandas as pd


def transform_weather(raw: dict) -> pd.DataFrame:
    # 1. Extract the daily data dictionary
    daily = raw["daily"]

    # 2. Create the DataFrame from the dictionary (time, temp, etc.)
    df = pd.DataFrame(daily)

    # 3. Add the city name as a new column (Pandas will broadcast it to all rows)
    df["city"] = raw["city"]

    # 4. Rename columns to match your schema
    df = df.rename(columns={
        "time": "fetch_date",
        "temperature_2m_max": "temp_max",
        "temperature_2m_min": "temp_min",
        "rain_sum": "rain_mm",
        "wind_speed_10m_max": "wind_max"
    })

    # 5. Format the date
    df["fetch_date"] = pd.to_datetime(df["fetch_date"]).dt.date
    return df.dropna()
