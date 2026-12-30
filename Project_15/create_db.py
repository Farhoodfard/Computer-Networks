
import sqlite3
from pathlib import Path


# تعیین مسیر دقیق پایگاه داده
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "UserDB.db"


def create_tables():
    """ایجاد جدول‌های کاربران و توکن‌های ورود."""

    # اتصال به پایگاه داده
    with sqlite3.connect(DATABASE_PATH) as connection:

        # فعال‌سازی ارتباط کلیدهای خارجی
        connection.execute("PRAGMA foreign_keys = ON")

        cursor = connection.cursor()

        # ایجاد جدول کاربران در صورت نبودن
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)

        # ایجاد جدول توکن‌های کاربران
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_tokens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                token TEXT NOT NULL UNIQUE,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE
            )
        """)

    print("Database tables created successfully.")


if __name__ == "__main__":
    create_tables()
