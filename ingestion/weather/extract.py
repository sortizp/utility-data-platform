import requests
import logging

logger = logging.getLogger(__name__)

BASE_URL = "https://api.open-meteo.com/v1/forecast"

def extract_weather(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": [
        "temperature_2m",
        "relativehumidity_2m",
        "precipitation",
        "windspeed_10m"
        ],
        "timezone": "auto", 
        "forecast_days": 1
    }

    logger.info(f"Extracting weather data for latitude: {latitude}, longitude: {longitude}")

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    payload = response.json()

    if "hourly" not in payload:
        raise ValueError(
            "Missing 'hourly' data in the response payload"
            )

    return payload