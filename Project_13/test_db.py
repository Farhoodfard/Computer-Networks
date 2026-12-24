
import sqlite3

# تعیین مسیر پایگاه داده
DATABASE_PATH = "UserDB.db"

# برقراری اتصال با پایگاه داده SQLite
connection = sqlite3.connect(DATABASE_PATH)

# ایجاد Cursor برای اجرای دستورات SQL
cursor = connection.cursor()

# اجرای دستور SQL برای دریافت تمام کاربران
cursor.execute("SELECT * FROM users")

# دریافت تمام رکوردهای جدول users
users = cursor.fetchall()

# نمایش تعداد کاربران
print("Number of users:", len(users))

# نمایش اطلاعات کاربران
print("\nUsers information:")

for user in users:
    print("ID:", user[0])
    print("Username:", user[1])
    print("Password:", user[2])
    print("--------------------")

# بستن Cursor و اتصال به پایگاه داده
cursor.close()
connection.close()
