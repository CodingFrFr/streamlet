import sqlite3
from contextlib import contextmanager
import bcrypt
import os

DB_NAME = "videos.db"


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
            CREATE TABLE IF NOT EXISTS videos (
                video_id INTEGER PRIMARY KEY AUTOINCREMENT,
                video_file_location TEXT NOT NULL UNIQUE
            )
        """)

def add_video(video_raw_video: bytes) -> bool:
    try:
        with db_session() as cursor:
            cursor.execute(
                "INSERT INTO videos (video_file_location) VALUES (?)",
                (video_location),
            )
        return True
    except sqlite3.IntegrityError:
        return False

def get_video(video_id) -> tuple | None:
    with db_session() as cursor:
        cursor.execute(
            "SELECT video_id, video_file_location FROM videos WHERE video_id = ?",
            (video_id,),
        )
        video = cursor.fetchone()

    if not user:
        return None

    stored_id, stored_username, display_name, stored_hash = user
    if not bcrypt.checkpw(password_raw.encode("utf-8"), stored_hash.encode("utf-8")):
        return None

    return (stored_id, stored_username, display_name)

init_db()
