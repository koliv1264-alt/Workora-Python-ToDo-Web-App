"""Everything that reads or changes the database. Each function takes an open connection, so check.py can
test it without Flask.

One rule for every query: values go in as ? placeholders, never pasted into the SQL text.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA = Path(__file__).with_name('schema.sql')


def connect(path: str) -> sqlite3.Connection:
    """Open the database file, making it if needed."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables(conn: sqlite3.Connection):
    """Make the tasks table from schema.sql."""
    conn.executescript(SCHEMA.read_text(encoding='utf-8'))


def as_dict(row: sqlite3.Row) -> dict:
    """Convert one row into a plain dictionary."""
    return {
        'id': row['id'],
        'title': row['title'],
        'due': row['due'],
        'done': bool(row['done']),
        'created': row['created']
    }


def add_task(conn: sqlite3.Connection, title: str, due: str | None) -> int:
    """Store a new open task and return its id."""
    cursor = conn.execute(
        'INSERT INTO tasks (title, due) VALUES (?, ?)',
        (title, due)
    )
    conn.commit()
    return cursor.lastrowid


def all_tasks(conn: sqlite3.Connection) -> list[dict]:
    """Return tasks: open first, then done; earliest due date first."""
    rows = conn.execute(
        '''
        SELECT * FROM tasks
        ORDER BY done ASC,
                 CASE WHEN due IS NULL OR due = '' THEN 1 ELSE 0 END ASC,
                 due ASC,
                 id ASC
        '''
    ).fetchall()
    return [as_dict(row) for row in rows]


def set_done(conn: sqlite3.Connection, task_id: int, done: bool) -> bool:
    """Mark a task done or open again."""
    cursor = conn.execute(
        'UPDATE tasks SET done = ? WHERE id = ?',
        (int(done), task_id)
    )
    conn.commit()
    return cursor.rowcount > 0


def delete_task(conn: sqlite3.Connection, task_id: int) -> bool:
    """Delete one task."""
    cursor = conn.execute(
        'DELETE FROM tasks WHERE id = ?',
        (task_id,)
    )
    conn.commit()
    return cursor.rowcount > 0
