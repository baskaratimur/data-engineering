import psycopg2
import pandas as pd

def cek_data():
    """cek data"""
    source_conn = psycopg2.connect(
        host="localhost",
        user="postgres",
        password="Jejakin2023!",
        dbname="postgres"
    )
    df = pd.read_sql("SELECT * FROM manusia;", source_conn)
    print(df.head())

cek_data()