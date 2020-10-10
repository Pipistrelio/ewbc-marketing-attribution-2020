# Changelog

## v2020.02
**Initial release**
- Set up Airflow DAG for daily attribution refresh.
- Added Google Ads and Facebook Ads extractors.
- Defined PostgreSQL schema and staging tables.

## v2020.07
**Stabilization**
- Improved retry logic for API fetch (v7 compatibility).
- Added currency normalization utilities.
- Created separate utils_normalize.py module.

## v2020.10
**Attribution model**
- Added SQL models for spend-to-leads attribution.
- Connected CRM leads table to ad spend data.
- Introduced final view `core_attribution` for analytics dashboards.
