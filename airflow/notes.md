# Developer Notes

### Background
When this pipeline was built, Airflow 1.10.10 was deployed on a single EC2 instance with LocalExecutor.  
We used cron-based scheduling (`0 6 * * *`) and manual restarts for failed DAGs.

### Known Issues (2020)
- Occasional API throttling from Facebook Marketing API (fixed later by batching).
- Early versions lacked retry logic on HTTP 429.
- Manual schema sync between Postgres and staging SQL scripts.

### Migration Plan (2021)
- Move from LocalExecutor → CeleryExecutor
- Replace local Postgres with managed RDS
- Add email alerts for failed DAGs
