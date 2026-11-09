from db import get_connection

conn = get_connection()
conn.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL
    )
""")

conn.commit()
conn.close()

print("Database created")