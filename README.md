# ewbc-marketing-attribution-2020

Automated data pipeline for **East West Bridge Centre** built during 2020
to consolidate marketing campaign data (Google Ads, Facebook Ads, CRM)
and produce daily attribution models for ROI reporting.

## Tech stack (2020)
- Python 3.8
- Apache Airflow 1.10
- PostgreSQL 11
- Requests, pandas, psycopg2

## What it does
1. Extracts daily campaign data from Google Ads & Facebook API (mocked here).
2. Normalizes and joins data with CRM leads.
3. Loads clean tables into PostgreSQL (schema: `stg_`, `core_`).
4. Runs Airflow DAG to orchestrate and timestamp daily updates.
5. Builds attribution table aggregating spend, leads, and conversions.

## Usage
```bash
pip install -r requirements.txt

# Run extractors manually
python scripts/fetch_google_ads.py
python scripts/fetch_facebook_ads.py

# Load results to Postgres
python scripts/load_to_postgres.py

# Orchestrate via Airflow (2020 style)
airflow scheduler &
airflow trigger_dag daily_attribution_dag
Notes
APIs are mocked using static JSONs for demo purposes.

In production, credentials were stored via Airflow Connections (Postgres backend).

Schema later migrated to Snowflake in 2022 (not covered here)
