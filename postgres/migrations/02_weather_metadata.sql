ALTER TABLE bronze.weather_raw
ADD COLUMN IF NOT EXISTS source VARCHAR(100);

ALTER TABLE bronze.weather_raw
ADD COLUMN IF NOT EXISTS location VARCHAR(100);

ALTER TABLE bronze.weather_raw
ADD COLUMN IF NOT EXISTS ingestion_id UUID;

ALTER TABLE bronze.weather_raw
ADD COLUMN IF NOT EXISTS payload_hash VARCHAR(64);

CREATE UNIQUE INDEX IF NOT EXISTS
weather_raw_payload_hash_idx
ON bronze.weather_raw(payload_hash);