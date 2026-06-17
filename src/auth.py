import hashlib
from .database import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, email, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO users(username,email,password_hash)
            VALUES (?,?,?)
            """,
            (
                username,
                email,
                hash_password(password)
            )
        )

        conn.commit()
        conn.close()

        return True, "Registration successful"

    except Exception as e:
        return False, str(e)

def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username=?
        AND password_hash=?
        """,
        (
            username,
            hash_password(password)
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user