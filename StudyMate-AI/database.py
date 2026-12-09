import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("studymate.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                exam_date TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER NOT NULL,
                topic TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY(subject_id) REFERENCES subjects(id) ON DELETE CASCADE
            )
        """)
        conn.commit()


def add_subject(name, topics, difficulty, exam_date):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO subjects (name, difficulty, exam_date) VALUES (?, ?, ?)",
            (name, difficulty, exam_date),
        )
        subject_id = cursor.lastrowid
        conn.executemany(
            "INSERT INTO tasks (subject_id, topic) VALUES (?, ?)",
            [(subject_id, topic) for topic in topics],
        )
        conn.commit()


def list_subjects():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT s.id, s.name, s.difficulty, s.exam_date,
                   COUNT(t.id) AS topic_count
            FROM subjects s
            LEFT JOIN tasks t ON t.subject_id = s.id
            GROUP BY s.id
            ORDER BY s.exam_date ASC, s.name ASC
        """).fetchall()
        return [dict(row) for row in rows]


def list_tasks():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT t.id, t.topic, t.completed, s.id AS subject_id,
                   s.name AS subject, s.difficulty, s.exam_date
            FROM tasks t
            JOIN subjects s ON s.id = t.subject_id
            ORDER BY s.exam_date ASC, t.id ASC
        """).fetchall()
        return [dict(row) for row in rows]


def get_all_tasks():
    return list_tasks()


def update_task_status(task_id, completed):
    with get_connection() as conn:
        conn.execute(
            "UPDATE tasks SET completed = ? WHERE id = ?",
            (1 if completed else 0, task_id),
        )
        conn.commit()


def delete_subject(subject_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks WHERE subject_id = ?", (subject_id,))
        conn.execute("DELETE FROM subjects WHERE id = ?", (subject_id,))
        conn.commit()


def get_progress():
    with get_connection() as conn:
        row = conn.execute("""
            SELECT COALESCE(SUM(completed), 0) AS completed, COUNT(*) AS total
            FROM tasks
        """).fetchone()
        return int(row["completed"]), int(row["total"])
