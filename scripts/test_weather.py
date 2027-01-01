from ingestion.weather.extract import extract_weather

def main():

    weather = extract_weather(
        latitude=40.7128,
        longitude=-74.0060,
    )

    print("Latitude:", weather["latitude"])
    print("Longitude:", weather["longitude"])

    print("Hourly Data:")
    print(list(weather["hourly"].keys()))

if __name__ == "__main__":
    main()