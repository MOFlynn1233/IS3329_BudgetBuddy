import sqlite3
import os

def get_connection():
    BASE_DIR = os.path.dirname(
        os.path.abspath(__file__)
    )

    db_path = os.path.join(
        BASE_DIR,
        "budgetbuddy.db"
    )
    print(f"Database Path: {db_path}")

    return sqlite3.connect(db_path)

