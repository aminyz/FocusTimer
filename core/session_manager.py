class SessionManager:
    def __init__(self, db):
        self.db = db
        self.current_task_id = None

    def set_task(self, task_id):
        self.current_task_id = task_id

    def save_session(self, start, end, duration):
        self.db.conn.execute(
            """
            INSERT INTO sessions (task_id, start_time, end_time, duration)
            VALUES (?, ?, ?, ?)
            """,
            (self.current_task_id, start, end, duration)
        )
        self.db.conn.commit()

    def get_total_for_task(self, task_id):
        cursor = self.db.conn.execute(
            "SELECT SUM(duration) FROM sessions WHERE task_id = ?", (task_id,)
        )
        result = cursor.fetchone()[0]
        return result if result else 0
