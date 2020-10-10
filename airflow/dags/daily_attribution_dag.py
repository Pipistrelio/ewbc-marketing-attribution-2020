from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta
from utils import extract_google_ads, extract_facebook_ads, load_postgres

default_args = {
    'owner': 'ewbc',
    'depends_on_past': False,
    'start_date': datetime(2020, 2, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=10),
}

dag = DAG(
    'daily_attribution_dag',
    default_args=default_args,
    schedule_interval='0 6 * * *',
    catchup=False
)

task_extract_google = PythonOperator(
    task_id='extract_google',
    python_callable=extract_google_ads,
    dag=dag
)

task_extract_fb = PythonOperator(
    task_id='extract_facebook',
    python_callable=extract_facebook_ads,
    dag=dag
)

task_load_pg = PythonOperator(
    task_id='load_postgres',
    python_callable=load_postgres,
    dag=dag
)

task_extract_google >> task_extract_fb >> task_load_pg
