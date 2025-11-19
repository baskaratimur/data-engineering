from etl_script.load_transform_pandas import load_transform, insert_to_postgres
from airflow.operators.python_operator import PythonOperator
from airflow import DAG
from datetime import datetime

default_args = {
    'owner': 'baskara',
    'depends_on_past': False,
}

dag = DAG(
    'etl_data_engineering_books',
    default_args=default_args,
    description='ETL for Data Engineering Books',
    schedule_interval='@daily',
    start_date=datetime(2023, 1, 1),
    catchup=False
)

load_transform_task = PythonOperator(
    task_id='load_transform',
    python_callable=load_transform,
    dag=dag,
)

insert_to_postgres_task = PythonOperator(
    task_id='insert_to_postgres',
    python_callable=insert_to_postgres,
    dag=dag,
)

load_transform_task >> insert_to_postgres_task