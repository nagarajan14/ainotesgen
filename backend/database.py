"""
database.py — SQLite database layer for AI Meeting Assistant
Handles meeting storage, retrieval, and deletion.
"""

import sqlite3
import json
from datetime import datetime
from backend.config import Config


def _get_connection():
    """Create a new SQLite connection with row factory."""
    conn = sqlite3.connect(str(Config.DATABASE_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database schema. Safe to call multiple times."""
    conn = _get_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS meetings (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                transcript  TEXT NOT NULL,
                summary     TEXT,
                key_points  TEXT,
                action_items TEXT,
                decisions   TEXT,
                language    TEXT DEFAULT 'en',
                created_at  TEXT NOT NULL
            )
        """)
        conn.commit()
    finally:
        conn.close()


def save_meeting(title, transcript, summary="", key_points=None,
                 action_items=None, decisions_taken=None, language="en"):
    """Save a meeting record. Returns the new meeting ID."""
    conn = _get_connection()
    try:
        cursor = conn.execute(
            """INSERT INTO meetings
               (title, transcript, summary, key_points, action_items, decisions, language, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                title,
                transcript,
                summary,
                json.dumps(key_points or []),
                json.dumps(action_items or []),
                json.dumps(decisions_taken or []),
                language,
                datetime.now().isoformat(),
            ),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def get_meetings():
    """Return all meetings, newest first."""
    conn = _get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM meetings ORDER BY created_at DESC"
        ).fetchall()
        return [_row_to_dict(r) for r in rows]
    finally:
        conn.close()


def get_meeting_by_id(meeting_id):
    """Return a single meeting by ID, or None."""
    conn = _get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM meetings WHERE id = ?", (meeting_id,)
        ).fetchone()
        return _row_to_dict(row) if row else None
    finally:
        conn.close()


def delete_meeting(meeting_id):
    """Delete a meeting by ID. Returns True if deleted."""
    conn = _get_connection()
    try:
        cursor = conn.execute("DELETE FROM meetings WHERE id = ?", (meeting_id,))
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()


def _row_to_dict(row):
    """Convert a sqlite3.Row to a plain dictionary with parsed JSON fields."""
    d = dict(row)
    for field in ("key_points", "action_items", "decisions"):
        if d.get(field):
            try:
                d[field] = json.loads(d[field])
            except (json.JSONDecodeError, TypeError):
                d[field] = []
    return d
