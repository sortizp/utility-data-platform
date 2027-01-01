import os
import logging
import requests

logger = logging.getLogger(__name__)

BASE_URL = (
    "https://api.eia.gov/v2/"
    "electricity/rto/region-data/data/"
)


def extract_eia(start_date, end_date):
    api_key = os.getenv("EIA_API_KEY")

    if not api_key:
        raise ValueError("EIA_API_KEY is missing")

    params = {
        "api_key": api_key,
        "frequency": "daily",
        "data[0]": "value",
        "facets[type][0]": "D",
        "start": start_date,
        "end": end_date,
        "length": 5000,
    }

    logger.info(
        "Extracting EIA data from %s to %s",
        start_date,
        end_date,
    )

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30,
    )

    response.raise_for_status()

    payload = response.json()

    if "response" not in payload:
        raise ValueError("Invalid EIA response")

    logger.info("EIA API extraction completed")

    return payload