import json
import psycopg2

# --- CONFIGURAZIONE DATABASE ---
DB_HOST = 'localhost'
DB_PORT = 6432
DB_NAME = 'aviation_data'
DB_USER = 'postgres'
DB_PASSWORD = 'p0stgres'
JSON_FILE = 'airports.json'  # percorso al tuo file JSON

# --- CONNESSIONE AL DATABASE ---
conn = psycopg2.connect(
    host=DB_HOST,
    port=DB_PORT,
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD
)
conn.set_client_encoding('UTF8')
cur = conn.cursor()

# --- CARICAMENTO DEL FILE JSON ---
with open(JSON_FILE, 'r', encoding='utf-8') as f:
    airports_data = json.load(f)

# --- PREPARAZIONE INSERT ---
insert_sql = """
INSERT INTO public.airports
(icao, iata, "name", city, state, country, elevation, lat, lon, tz)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# --- ITERAZIONE SUI RECORD ---
for icao_code, info in airports_data.items():
    cur.execute(
        insert_sql,
        (
            info.get('icao'),
            info.get('iata'),
            info.get('name'),
            info.get('city'),
            info.get('state'),
            info.get('country'),
            info.get('elevation'),
            info.get('lat'),
            info.get('lon'),
            info.get('tz')
        )
    )

# --- SALVATAGGIO E CHIUSURA ---
conn.commit()
cur.close()
conn.close()

print(f"Inseriti {len(airports_data)} aeroporti nella tabella 'airports'.")