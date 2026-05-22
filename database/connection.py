import sqlite3

def connect(db_path: str) -> tuple[sqlite3.Connection, sqlite3.Cursor]:
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    return connection, cursor

