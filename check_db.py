
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("SELECT id, username, email FROM users")

records = cursor.fetchall()

for row in records:
    print(row)

conn.close()
