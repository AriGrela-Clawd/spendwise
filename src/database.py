import sqlite3, os
DB_PATH = os.path.expanduser(f"~/.config/spendwise/data.db")
def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT, category TEXT, created_at TEXT)')
    conn.commit()
    conn.close()
def get_conn():
    return sqlite3.connect(DB_PATH)
