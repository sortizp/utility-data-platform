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

# Utility Data Platform Directory Structure

```text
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
```

## Overview

- **`airflow/`**: Orchestration workflows, task logs, configuration files, and custom plugins.
- **`ingestion/`**: Data extraction and ingestion modules for external sources (Weather and EIA).
- **`postgres/`**: Database initialization scripts and schemas (`01_init.sql`).
- **`dbt/`**: Data transformation models, tests, and documentation.
- **`api/`**: Backend service endpoints for exposing platform data.
- **`tests/`**: Automated unit and integration tests.
- **`docs/`**: Project documentation and visual assets (`screenshots/`).
- **`scripts/`**: Utility and automation scripts for maintenance or deployment.
- **Root configuration files**: Container orchestration (`docker-compose.yml`), environment variables (`.env`), Git exclusions (`.gitignore`), and project overview (`README.md`).
