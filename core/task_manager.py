class TaskManager:
    def __init__(self, db):
        self.db = db

    def add_task(self, name, color="#3B82F6", target_time=0):
        self.db.conn.execute(
            "INSERT INTO tasks (name, color, target_time) VALUES (?, ?, ?)",
            (name, color, target_time)
        )
        self.db.conn.commit()

    def get_tasks(self):
        cursor = self.db.conn.execute(
            "SELECT id, name, color, target_time FROM tasks"
        )
        return cursor.fetchall()
    def delete_task(self, task_id):
        self.db.conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.db.conn.commit()
