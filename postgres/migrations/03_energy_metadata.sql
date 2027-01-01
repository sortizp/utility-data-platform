ALTER TABLE bronze.energy_raw
ADD COLUMN IF NOT EXISTS source VARCHAR(100);

ALTER TABLE bronze.energy_raw
ADD COLUMN IF NOT EXISTS ingestion_id UUID;

ALTER TABLE bronze.energy_raw
ADD COLUMN IF NOT EXISTS payload_hash VARCHAR(64);

ALTER TABLE bronze.energy_raw
ADD COLUMN IF NOT EXISTS start_date DATE;

ALTER TABLE bronze.energy_raw
ADD COLUMN IF NOT EXISTS end_date DATE;

CREATE UNIQUE INDEX IF NOT EXISTS
energy_raw_payload_hash_idx
ON bronze.energy_raw(payload_hash);