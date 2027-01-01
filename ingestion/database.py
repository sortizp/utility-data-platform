import os
import json
import hashlib
import uuid
import logging

import psycopg
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

def get_database_connection():
    """
    Establishes a connection to the PostgreSQL database using credentials from environment variables.

    Returns:
        psycopg.Connection: A connection object to the PostgreSQL database.
    """
    try:
        conn = psycopg.connect(
            host=os.getenv("WAREHOUSE_HOST", "localhost"),
            port=int(os.getenv("WAREHOUSE_PORT", "5432")),
            dbname=os.getenv("WAREHOUSE_DB", "utility_dw"),
            user=os.getenv("WAREHOUSE_USER"),
            password=os.getenv("WAREHOUSE_PASSWORD"),
            connect_timeout=10,
        )
        return conn
    except Exception as e:
        logger.error(f"Error connecting to the database: {e}")
        raise

def load_weather(payload, location="Los Angeles"):
    canonical_json = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    )

    payload_hash = hashlib.sha256(
        canonical_json.encode("utf-8")
        ).hexdigest()

    ingestion_id = str(uuid.uuid4())

    sql = """
        INSERT INTO bronze.weather_raw (
            source,
            location,
            ingestion_id,
            payload_hash,
            payload
        )
        VALUES (
            %s,
            %s,
            %s,
            %s,
            %s::jsonb
        )
        ON CONFLICT (payload_hash) DO NOTHING
        RETURNING id;
    """

    with get_database_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                sql,
                (
                    "open-meteo",
                    location,
                    ingestion_id,
                    payload_hash,
                    canonical_json,
                ),
            )
            result = cursor.fetchone()
    
    if result:
        logger.info("Weather ingestion succeeded: id=%s", result[0])
        return result[0]
    
    logger.info("Duplicate weather payload skipped")
    return None

def load_energy(payload, start_date, end_date):
    canonical_json = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    )

    payload_hash = hashlib.sha256(
        canonical_json.encode("utf-8")
    ).hexdigest()

    ingestion_id = str(uuid.uuid4())

    sql = """
        INSERT INTO bronze.energy_raw (
            source,
            ingestion_id,
            payload_hash,
            start_date,
            end_date,
            payload
        )
        VALUES (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s::jsonb
        )
        ON CONFLICT (payload_hash) DO NOTHING
        RETURNING id;
    """

    with get_database_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                sql,
                (
                    "eia",
                    ingestion_id,
                    payload_hash,
                    start_date,
                    end_date,
                    canonical_json,
                ),
            )

            result = cursor.fetchone()

    if result:
        logger.info(
            "Energy ingestion succeeded: id=%s",
            result[0],
        )

        return result[0]

    logger.info("Duplicate energy payload skipped")

    return None
