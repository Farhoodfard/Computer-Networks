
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
