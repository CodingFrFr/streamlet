import sqlite3
from contextlib import contextmanager
import bcrypt

DB_NAME = "users.db"
# Im gonna have another db for file location
# it would have an autoincrement int key that would be coded using hashids

@contextmanager
def db_session():
    conn = sqlite3.connect(DB_NAME)
    try:
        with conn:
            yield conn.cursor()
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_db():
    with db_session() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

def add_user(username: str, display_name: str, password: str) -> bool:
    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    try:
        with db_session() as cursor:
            cursor.execute(
                "INSERT INTO users (username, display_name, password_hash) VALUES (?, ?, ?)",
                (username, display_name, password_hash.decode("utf-8")),
            )
        return True
    except sqlite3.IntegrityError:
        return False

def get_user(username: str, password_raw: str) -> tuple | None:
    with db_session() as cursor:
        cursor.execute(
            "SELECT user_id, username, display_name, password_hash FROM users WHERE username = ?",
            (username,),
        )
        user = cursor.fetchone()

    if not user:
        return None

    stored_id, stored_username, display_name, stored_hash = user
    if not bcrypt.checkpw(password_raw.encode("utf-8"), stored_hash.encode("utf-8")):
        return None

    return (stored_id, stored_username, display_name)

init_db()
