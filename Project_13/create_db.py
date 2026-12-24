
import sqlite3

# اتصال مستقیم به پایگاه داده SQLite
connection = sqlite3.connect("UserDB.db")

# ایجاد Cursor برای اجرای دستورات SQL
cursor = connection.cursor()

# ایجاد جدول کاربران
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
""")

# ذخیره تغییرات و بستن اتصال
connection.commit()
connection.close()

print("Users table created successfully.")

