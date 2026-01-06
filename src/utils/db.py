import sqlite3
from pathlib import Path


def get_db_connection(db_path: str):
    """
    Creates and returns a SQLite database connection.
    """
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def initialize_database(conn, schema_path: str):
    """
    Initializes the database using the schema.sql file.
    """
    with open(schema_path, "r") as f:
        schema_sql = f.read()

    conn.executescript(schema_sql)
    conn.commit()
