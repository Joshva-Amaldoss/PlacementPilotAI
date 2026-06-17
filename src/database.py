import sqlite3
from pathlib import Path

DB_PATH = Path("placementpilot.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_activity (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        activity_type TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resume_scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        ats_score INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS interview_scores (
        d INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        score INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def save_activity(username, activity_type):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO user_activity
        (username, activity_type)
        VALUES (?, ?)
        """,
        (username, activity_type)
    )

    conn.commit()
    conn.close()

def get_user_activity(username):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT activity_type,
               created_at
        FROM user_activity
        WHERE username = ?
        ORDER BY created_at DESC
        """,
        (username,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows

def save_resume_score(username, ats_score):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO resume_scores
        (username, ats_score)
        VALUES (?, ?)
        """,
        (username, ats_score)
    )

    conn.commit()
    conn.close()

def get_resume_scores(username):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT ats_score,
               created_at
        FROM resume_scores
        WHERE username=?
        ORDER BY created_at DESC
        """,
        (username,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows

def save_interview_score(username, score):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO interview_scores
        (username, score)
        VALUES (?, ?)
        """,
        (username, score)
    )

    conn.commit()
    conn.close()

def get_interview_scores(username):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT score,
               created_at
        FROM interview_scores
        WHERE username = ?
        ORDER BY created_at DESC
        """,
        (username,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows

def get_total_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_total_resume_analyses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM resume_scores")

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_total_interviews():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM interview_scores")

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_total_activities():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM user_activity")

    count = cursor.fetchone()[0]

    conn.close()

    return count