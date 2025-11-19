import requests
import json
import pandas as pd
import psycopg2

CSV_PATH = '/opt/airflow/elt_script/folder/data_engineering_books.csv'

def load_transform():
    query = "Data Engineering"
    all_docs = [ ]
    for page in range(1, 4):
        url = f"https://openlibrary.org/search.json?q={query.replace(' ', '+')}&page={page}"
        response = requests.get(url)
        data = response.json()
        docs = data.get('docs', [])
        all_docs.extend(docs)
        dataDocs = []
        for doc in all_docs[:10]:
            title = doc.get('title', 'N/A')
            author = doc.get('author_name', ['N/A'])[0]
            first_publish_year = doc.get('first_publish_year', 'N/A')
            dataDocs.append({
                'title': title,
                'author': author,
                'first_publish_year': first_publish_year
            })
    df = pd.DataFrame(dataDocs)
    df.to_csv(CSV_PATH, index=False)
    print("Data saved to data_engineering_books.csv")

def insert_to_postgres():
    conn = psycopg2.connect(
        host="host.docker.internal",
        user="postgres",
        password="Jejakin2023!",
        dbname="postgres"
    )
    cur = conn.cursor()
    cur.execute("TRUNCATE TABLE datadocs RESTART IDENTITY CASCADE;")    
    with open(CSV_PATH, 'r') as f:
        # cur.copy_expert("COPY datadocs FROM STDIN WITH CSV HEADER", f)
        # mengcopy column dengan sesuai
        cur.copy_expert("""
        COPY datadocs (title, author, first_publish_year)
        FROM STDIN WITH CSV HEADER
    """, f)

    conn.commit()
    cur.close()
    print(f"Loaded data to postgres complete")
