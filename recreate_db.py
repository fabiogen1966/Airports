import psycopg2

conn = psycopg2.connect(host='localhost', port=6432, dbname='postgres', user='postgres', password='p0stgres')
conn.autocommit = True
cur = conn.cursor()

cur.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname='aviation_data' AND pid <> pg_backend_pid()")
cur.execute("DROP DATABASE IF EXISTS aviation_data")
cur.execute("CREATE DATABASE aviation_data ENCODING 'UTF8' LC_COLLATE 'en_US.UTF-8' LC_CTYPE 'en_US.UTF-8' TEMPLATE template0")
print("Database ricreato con encoding UTF8")

cur.close()
conn.close()
