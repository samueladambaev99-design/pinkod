import sqlite3

def get_connection():
    return sqlite3.connect("library.db")

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        genre TEXT,
        author TEXT,
        is_borrowed INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()
