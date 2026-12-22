-- Standard medallion architecture layers.
-- BRONZE = Raw data layer, where data is ingested in its original format.
-- SILVER = Cleansed and enriched data layer, where data is transformed and standardized.
-- GOLD = Aggregated and curated data layer, where data is optimized for analytics and reporting.

CREATE SCHEMA IF NOT EXISTS bronze;
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;

CREATE TABLE IF NOT EXISTS bronze.weather_raw (
    id BIGSERIAL PRIMARY KEY,
    ingestion_timestamp TIMESTAMPTZ DEFAULT NOW(),
    payload JSONB NOT NULL
);

CREATE TABLE IF NOT EXISTS bronze.energy_raw (
    id BIGSERIAL PRIMARY KEY,
    ingestion_timestamp TIMESTAMPTZ DEFAULT NOW(),
    payload JSONB NOT NULL
);