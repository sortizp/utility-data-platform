# Utility Data Platform

End-to-end data engineering platform built with:

- Airflow
- PostgreSQL
- dbt
- Great Expectations
- FastAPI

## Architecture

Coming soon

## Setup

docker compose up -d

## Directory Structure
utility-data-platform/
│
├── airflow/
│   ├── dags/
│   ├── logs/
│   ├── config/
│   └── plugins/
│
├── ingestion/
│   ├── weather/
│   └── eia/
│
├── postgres/
│   └── init/
│       └── 01_init.sql
│
├── dbt/
│
├── api/
│
├── tests/
│
├── docs/
│   └── screenshots/
│
├── scripts/
│
├── docker-compose.yml
├── .env
├── .gitignore
└── README.md