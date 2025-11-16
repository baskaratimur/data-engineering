import psycopg2
import pandas as pd
import os

# Folder untuk menyimpan CSV sementara
CSV_MANUSIA_PATH = "/opt/airflow/elt_script/folder/manusia.csv"
CSV_JOB_PATH = "/opt/airflow/elt_script/folder/job.csv"


def dump_manusia_to_csv():
    source_conn = psycopg2.connect(
        host="host.docker.internal",
        user="postgres",
        password="Jejakin2023!",
        dbname="postgres"
    )
    df = pd.read_sql("SELECT * FROM manusia;", source_conn)
    
    # Ini akan mengubah 1.0 menjadi 1 atau NaN (NULL)
    if 'job_id' in df.columns:
        df['job_id'] = pd.to_numeric(df['job_id'], errors='coerce').astype('Int64')

    os.makedirs(os.path.dirname(CSV_MANUSIA_PATH), exist_ok=True)
    
    df.to_csv(CSV_MANUSIA_PATH, index=False) 
    source_conn.close()
    print(f"Dumped {len(df)} rows to {CSV_MANUSIA_PATH}")

def load_manusia_from_csv():
    """Load CSV ke destination Postgres"""
    dest_conn = psycopg2.connect(
        host="destination_postgres",
        user="user",
        password="password",
        dbname="destination_db"
    )
    cur = dest_conn.cursor()
    
    # Optional: truncate table sebelum load agar tidak duplicate
    cur.execute("TRUNCATE TABLE manusia RESTART IDENTITY CASCADE;")
    
    with open(CSV_MANUSIA_PATH, 'r') as f:
        cur.copy_expert("COPY manusia FROM STDIN WITH CSV HEADER", f)
    dest_conn.commit()
    cur.close()
    dest_conn.close()
    print(f"Loaded data from {CSV_MANUSIA_PATH} to destination_db.manusia")

def dump_job_to_csv():
    source_conn = psycopg2.connect(
        host="host.docker.internal",
        user="postgres",
        password="Jejakin2023!",
        dbname="postgres"
    )
    df = pd.read_sql("SELECT * FROM job;", source_conn)
    
    # Ini akan mengubah 1.0 menjadi 1 atau NaN (NULL)
    if 'job_id' in df.columns:
        df['job_id'] = pd.to_numeric(df['job_id'], errors='coerce').astype('Int64')
    # Ketika to_csv dijalankan, Int64 akan ditulis sebagai integer bersih (1, 2, bukan 1.0)

    os.makedirs(os.path.dirname(CSV_JOB_PATH), exist_ok=True)
    
    df.to_csv(CSV_JOB_PATH, index=False) 
    source_conn.close()
    print(f"Dumped {len(df)} rows to {CSV_JOB_PATH}")

def load_job_from_csv():
    """Load CSV ke destination Postgres"""
    dest_conn = psycopg2.connect(
        host="destination_postgres",
        user="user",
        password="password",
        dbname="destination_db"
    )
    cur = dest_conn.cursor()
    
    # Optional: truncate table sebelum load agar tidak duplicate
    cur.execute("TRUNCATE TABLE job RESTART IDENTITY CASCADE;")
    
    with open(CSV_JOB_PATH, 'r') as f:
        cur.copy_expert("COPY job FROM STDIN WITH CSV HEADER", f)
    dest_conn.commit()
    cur.close()
    dest_conn.close()
    print(f"Loaded data from {CSV_JOB_PATH} to destination_db.job")


def create_tables_if_not_exist():
    dest_conn = psycopg2.connect(
        host="destination_postgres",
        user="user",
        password="password",
        dbname="destination_db"
    )
    cur = dest_conn.cursor()
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS job (
            job_id INTEGER PRIMARY KEY,
            nama_job TEXT
        );
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS manusia (
            id INTEGER PRIMARY KEY,
            nama TEXT,
            umur INTEGER,
            alamat TEXT,
            job_id INTEGER REFERENCES job(job_id)
        );
    """)
    
    dest_conn.commit()
    cur.close()
    dest_conn.close()
