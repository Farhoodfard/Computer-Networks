
import sqlite3
from pathlib import Path


class DatabaseManager:
    """مدیریت تمام ارتباطات با پایگاه داده کاربران."""

    def __init__(self, database_path):
        self.database_path = Path(database_path)

    def find_user(self, username, password):
        """جست‌وجوی کاربر با نام کاربری غیرحساس به حروف بزرگ و کوچک."""

        try:
            with sqlite3.connect(self.database_path) as connection:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT id, username
                    FROM users
                    WHERE username COLLATE NOCASE = ? AND password = ?
                    """,
                    (username, password)
                )

                return cursor.fetchone()

        except sqlite3.Error as error:
            raise RuntimeError("Database operation failed") from error

    def save_token(self, user_id, token):
        """ذخیره توکن جدید و جایگزینی توکن قبلی کاربر."""

        try:
            with sqlite3.connect(self.database_path) as connection:
                cursor = connection.cursor()

                # حذف توکن قبلی کاربر
                cursor.execute(
                    "DELETE FROM user_tokens WHERE user_id = ?",
                    (user_id,)
                )

                # ذخیره توکن جدید
                cursor.execute(
                    """
                    INSERT INTO user_tokens (user_id, token)
                    VALUES (?, ?)
                    """,
                    (user_id, token)
                )

        except sqlite3.Error as error:
            raise RuntimeError("Database operation failed") from error

    def find_user_by_token(self, token):
        """پیدا کردن کاربر از طریق توکن معتبر."""

        try:
            with sqlite3.connect(self.database_path) as connection:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT users.id, users.username
                    FROM users
                    INNER JOIN user_tokens
                    ON users.id = user_tokens.user_id
                    WHERE user_tokens.token = ?
                    """,
                    (token,)
                )

                return cursor.fetchone()

        except sqlite3.Error as error:
            raise RuntimeError("Database operation failed") from error
