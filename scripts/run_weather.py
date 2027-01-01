import logging
from ingestion.weather.extract import extract_weather
from ingestion.database import load_weather

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

def main():
    payload = extract_weather(
        latitude=34.05,
        longitude=118.24,
    )

    record_id = load_weather(
        payload=payload,
        location="Los Angeles",
    )

    if record_id:
        print(f"Weather loaded successfully. ID: {record_id}")
    else:
        print(f"Weather payload already exists. Skipped")


if __name__ == "__main__":
    main()