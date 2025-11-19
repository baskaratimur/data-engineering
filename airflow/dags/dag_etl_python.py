from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime
from etl_script.load_transform_python import load_transform, insert_to_postgres

def load_data(ti):
    data = load_transform()
    ti.xcom_push(key='data_list', value=data)

def insert_data(ti):
    data = ti.xcom_pull(key='data_list', task_ids='load_transform_python')
    insert_to_postgres(data)

default_args = {
    'owner': 'baskara',
    'depends_on_past': False,
}

dag = DAG(
    'etl_data_engineering_books_python',
    default_args=default_args,
    description='ETL for Data Engineering Books using pure Python',
    schedule_interval='@daily',
    start_date=datetime(2023, 1, 1),
    catchup=False
)

load_transform_task = PythonOperator(
    task_id='load_transform_python',
    python_callable=load_data,
    provide_context=True,
    dag=dag,
)

insert_to_postgres_task = PythonOperator(
    task_id='insert_to_postgres_python',
    python_callable=insert_data,
    provide_context=True,
    dag=dag,
)

load_transform_task >> insert_to_postgres_task
