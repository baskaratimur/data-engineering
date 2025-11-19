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
def insert_manual():
    conn = psycopg2.connect(
        host="localhost",
        user="postgres",
        password="Jejakin2023!",
        dbname="postgres"
    )
    cur = conn.cursor()

    data = [
        ("baskara", 23, "depok"),
        ("udin", 30, "jakarta"),
    ]

    insert_query = """
        INSERT INTO manusia (nama, umur, alamat)
        VALUES (%s, %s, %s)
    """

    cur.executemany(insert_query, data)
    conn.commit()

    rowcount = cur.rowcount  # jumlah row berhasil insert

    cur.close()
    conn.close()

    return f"{rowcount} rows inserted"

print(insert_manual())

