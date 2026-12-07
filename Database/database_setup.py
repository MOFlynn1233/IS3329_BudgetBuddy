from Database.db import get_connection

conn = get_connection()

conn.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS budget (
    amount REAL
)
""")

cursor = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)

print(cursor.fetchall())

conn.commit()
conn.close()

print("Database created")