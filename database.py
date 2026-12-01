"""SQLite database: reminders aur to-do list ko permanently save karta hai."""
import os
import time
import sqlite3

# Database file project folder mein hi banegi: jarvis.db
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jarvis.db")


def _execute(query, params=()):
    """INSERT / UPDATE / DELETE ke liye. Har call apna connection kholta hai
    (isliye reminder thread se bhi safe hai)."""
    conn = sqlite3.connect(DB_PATH)
    try:
        cur = conn.execute(query, params)
        conn.commit()
        return cur
    finally:
        conn.close()


def _fetch(query, params=()):
    """SELECT ke liye."""
    conn = sqlite3.connect(DB_PATH)
    try:
        return conn.execute(query, params).fetchall()
    finally:
        conn.close()


def init_db():
    _execute("""CREATE TABLE IF NOT EXISTS reminders (
                    id      INTEGER PRIMARY KEY AUTOINCREMENT,
                    task    TEXT NOT NULL,
                    lang    TEXT NOT NULL,
                    due_at  REAL NOT NULL,
                    done    INTEGER DEFAULT 0)""")
    _execute("""CREATE TABLE IF NOT EXISTS todos (
                    id         INTEGER PRIMARY KEY AUTOINCREMENT,
                    task       TEXT NOT NULL,
                    created_at REAL NOT NULL)""")


# ===== Reminders =====
def add_reminder(task, lang, due_at):
    return _execute("INSERT INTO reminders (task, lang, due_at) VALUES (?, ?, ?)",
                    (task, lang, due_at)).lastrowid


def mark_reminder_done(reminder_id):
    _execute("UPDATE reminders SET done = 1 WHERE id = ?", (reminder_id,))


def get_pending_reminders():
    return _fetch("SELECT id, task, lang, due_at FROM reminders "
                  "WHERE done = 0 ORDER BY due_at")


# ===== To-do list =====
def add_todo(task):
    _execute("INSERT INTO todos (task, created_at) VALUES (?, ?)", (task, time.time()))


def get_todos():
    return [row[0] for row in _fetch("SELECT task FROM todos ORDER BY id")]


def remove_todo(text):
    """Jis item mein ye text ho use hata do. Kitne hate, wo return karta hai."""
    return _execute("DELETE FROM todos WHERE task LIKE ?", (f"%{text}%",)).rowcount


def clear_todos():
    _execute("DELETE FROM todos")


init_db()   # import hote hi tables ban jaati hain (agar pehle se nahi hain)