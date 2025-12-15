import sqlite3
from datetime import datetime
from pathlib import Path


DB_PATH = Path("data/focus.db")


class Database:
    def __init__(self):
        DB_PATH.parent.mkdir(exist_ok=True)
        self.conn = sqlite3.connect(DB_PATH)
        self.create_tables()

    def create_tables(self):
        query = """
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            start_time TEXT,
            end_time TEXT,
            duration INTEGER
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def add_session(self, start_time, end_time, duration):
        self.conn.execute(
            "INSERT INTO sessions (start_time, end_time, duration) VALUES (?, ?, ?)",
            (start_time, end_time, duration)
        )
        self.conn.commit()

    def get_today_total(self):
        today = datetime.now().date().isoformat()
        query = """
        SELECT SUM(duration) FROM sessions
        WHERE DATE(start_time) = ?
        """
        cursor = self.conn.execute(query, (today,))
        result = cursor.fetchone()[0]
        return result or 0

    def create_tables(self):
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            color TEXT,
            target_time INTEGER DEFAULT 0
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER,
            start_time TEXT,
            end_time TEXT,
            duration INTEGER,
            FOREIGN KEY(task_id) REFERENCES tasks(id)
        )
        """)
        self.conn.commit()
