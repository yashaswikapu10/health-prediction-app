import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.execute("SELECT * FROM patients")

rows = cursor.fetchall()

print("Number of rows:", len(rows))

for row in rows:
    print(row)

conn.close()