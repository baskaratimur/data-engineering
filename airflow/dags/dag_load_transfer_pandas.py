from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime
from elt_script.dump_and_load_pandas import dump_manusia_to_csv, load_manusia_from_csv, dump_job_to_csv, load_job_from_csv, create_tables_if_not_exist


default_args = {
    'owner': 'baskara',
}

dag = DAG(
    dag_id="dag_load_transfer_pandas",
    default_args=default_args,
    description="ETL manusia table via CSV",
    schedule_interval='0 1 * * 0',  # setiap minggu, jam 1 pagi
    start_date=datetime(2023, 1, 1),
    catchup=False,
)

task_create_tables = PythonOperator(
    task_id="create_tables_if_not_exist",
    python_callable=create_tables_if_not_exist,
    dag=dag
)

task_dump_manusia = PythonOperator(
    task_id="dump_manusia",
    python_callable=dump_manusia_to_csv,
    dag=dag
)

task_load_manusia = PythonOperator(
    task_id="load_manusia",
    python_callable=load_manusia_from_csv,
    dag=dag
)

task_dump_job = PythonOperator(
    task_id="dump_job",
    python_callable=dump_job_to_csv,
    dag=dag
)

task_load_job = PythonOperator(
    task_id="load_job",
    python_callable=load_job_from_csv,
    dag=dag
)

task_create_tables >> task_dump_job >> task_load_job >> task_dump_manusia >> task_load_manusia
