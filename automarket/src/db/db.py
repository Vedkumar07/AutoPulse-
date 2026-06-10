import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, '..', 'automarket.db')
DB_PATH = os.path.abspath(DB_PATH)

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    return conn

def init_db():
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema = f.read()
    conn = get_conn()
    conn.executescript(schema)
    conn.commit()
    conn.close()

def insert_make(conn, make_id, make_name):
    cur = conn.cursor()
    cur.execute('INSERT OR IGNORE INTO makes(make_id, make_name) VALUES (?, ?)', (make_id, make_name))

def insert_model(conn, make_id, model_name):
    cur = conn.cursor()
    cur.execute('INSERT INTO models(make_id, model_name) VALUES (?, ?)', (make_id, model_name))

if __name__ == '__main__':
    init_db()
    print('Initialized DB at', DB_PATH)
