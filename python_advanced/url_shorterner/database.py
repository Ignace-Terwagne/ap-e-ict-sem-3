import sqlite3
from contextlib import contextmanager
def init_db():
    con = sqlite3.connect("database.db")
    cursor = con.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS shortUrls (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   code VARCHAR(15) UNIQUE NOT NULL,
                   url TEXT NOT NULL)
                   ''')

@contextmanager
def get_cursor():
    con = sqlite3.connect("database.db")
    cursor = con.cursor()
    try:
        yield cursor
        con.commit()
    finally:
        cursor.close()
        con.close()
        