import psycopg2

conn = psycopg2.connect(host='localhost', port=6432, dbname='aviation_data', user='postgres', password='p0stgres')
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS public.airports (
    icao VARCHAR(10) PRIMARY KEY,
    iata VARCHAR(10),
    name VARCHAR(255),
    city VARCHAR(255),
    state VARCHAR(255),
    country VARCHAR(10),
    elevation INTEGER,
    lat DOUBLE PRECISION,
    lon DOUBLE PRECISION,
    tz VARCHAR(100)
)
""")

conn.commit()
print("Tabella 'airports' creata.")
cur.close()
conn.close()
