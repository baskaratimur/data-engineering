from airflow import DAG 
from datetime import datetime
from airflow.operators.python_operator import PythonOperator
import subprocess

def dump_and_load():
    script_path = '/opt/airflow/elt_script/dump_and_load_subprosses.py'
    result = subprocess.run(['python', script_path], capture_output = True, text=True)
    if result.returncode != 0:
        raise Exception(f"Script failed with error: {result.stderr}")
    else:
        print(result.stdout)

default_args = {
    'owner': 'baskara',
}

dag=DAG(
    dag_id='dag_load_transfer',
    default_args=default_args,
    description='A simple DAG to dump and load PostgreSQL data',
    # scheduler tiap jalan 1 hari minggu
    schedule_interval = '0 1 * * 0',
    start_date=datetime(2023, 1, 1),
    # catchup di matikan supaya gak ngejalanin task lama
    catchup=False,
)
task_dump_and_load = PythonOperator(
    task_id='dump_and_load_task',   
    python_callable=dump_and_load,
    dag=dag,
)