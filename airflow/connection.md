# Airflow Connections (2020 setup)

These were defined manually via the Airflow UI and stored in Postgres metadata DB.

| Conn ID | Type       | Host         | Extra                                |
|----------|-------------|--------------|--------------------------------------|
| `pg_ewbc` | Postgres   | localhost    | `{"schema":"public"}`                |
| `gads_api` | HTTP       | ads.google.com | `{"version":"v7","auth":"service"}`
| `fb_api`   | HTTP       | graph.facebook.com | `{"version":"7.0"}`           |

> Note: Secrets were stored locally under `/usr/local/airflow/keys/` at the time.
