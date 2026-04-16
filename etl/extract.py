"""Pulls weather data from the free Open-Meteo API """
import requests


def fetch_weather(city: str, latitude: float, longitude: float, start_date: str, end_date: str) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": ["temperature_2m_max", "temperature_2m_min", "rain_sum", "wind_speed_10m_max"],
        "start_date": start_date,
        "end_date": end_date,
        "timezone": "auto"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    data["city"] = city
    return data
