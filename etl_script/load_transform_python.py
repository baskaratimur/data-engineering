import requests
import json
import psycopg2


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
        for doc in all_docs[:4]:
            title = doc.get('title', 'N/A')
            author = doc.get('author_name', ['N/A'])[0]
            first_publish_year = doc.get('first_publish_year', 'N/A')
            dataDocs.append({
                'title': title,
                'author': author,
                'first_publish_year': first_publish_year
            })
    return dataDocs

def insert_to_postgres(list_data):
    conn = psycopg2.connect(
        host="host.docker.internal",
        user="postgres",
        password="Jejakin2023!",
        dbname="postgres"
    )
    cur = conn.cursor()
    cur.execute("TRUNCATE TABLE datadocs RESTART IDENTITY CASCADE;")    
    query = "insert into datadocs (title, author, first_publish_year) values (%s, %s, %s)"
    for data in list_data:
        cur.execute(query, (data['title'], data['author'], data['first_publish_year']))
    conn.commit()
    cur.close()
