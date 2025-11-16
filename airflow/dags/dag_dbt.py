from airflow import DAG
from datetime import datetime
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

default_args = {
    'owner': 'baskara',
    'depends_on_past': False
}

dag = DAG(
    "dag_dbt",
    default_args=default_args,
    start_date=datetime(2025, 5, 8),
    catchup=False,
    schedule_interval=None
)

task_transforms_dbt = DockerOperator(
    task_id='transformation_using_dbt',
    image='ghcr.io/dbt-labs/dbt-postgres:1.4.7',
    command=[
        "run",
        "--profiles-dir", "/root/.dbt",
        "--project-dir", "/opt/dbt",
        "--full-refresh"
    ],
    # setelah container selesai langsung di hapus
    auto_remove=True,
    # airflow memakai docker daemon untuk membuat container baru
    docker_url="unix://var/run/docker.sock",
    network_mode="project_elt_project_network",
    mounts=[
        # Mount DBT project
        Mount(
            source="C:/Users/baska/automation/data/project_elt/postgres_transformation_elt",
            target="/opt/dbt",
            type="bind"
        ),
        # Mount profiles.yml
        Mount(
            source="C:/Users/baska/.dbt",
            target="/root/.dbt",
            type="bind"
        )
    ],
    mount_tmp_dir=False,
    dag=dag
)
