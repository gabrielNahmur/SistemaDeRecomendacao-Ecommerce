import sqlite3

def get_db_connection():
    return sqlite3.connect('tracking.db')

def create_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tracking (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL
        )
    """)
    conn.commit()

def add_tracking_code(code, status):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO tracking (code, status) VALUES (?, ?)", (code, status))
    conn.commit()

def get_tracking_status(code):
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tracking WHERE code = ?", (code,))
    tracking = cursor.fetchone()
    return tracking
