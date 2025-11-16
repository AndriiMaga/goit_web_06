import sqlite3
from contextlib import contextmanager

database = 'university.db'

@contextmanager
def make_connection(db_file):
    conn = sqlite3.connect(db_file)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()