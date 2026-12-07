from Database.db import get_connection


def get_monthly_budget():
    conn = get_connection()

    cursor = conn.execute("""
        SELECT amount
        FROM budget
        LIMIT 1
        """)

    result = cursor.fetchone()
    conn.close()
    if result:
        return result[0]
    return 800.00

def update_budget(amount):
    conn = get_connection()
    conn.execute("DELETE FROM budget")

    conn.execute("""
        INSERT INTO budget
        (amount)
        VALUES (?)
        """, (amount,))

    conn.commit()
    conn.close()

def calculate_remaining_budget(budget,total_spending):
    #Calculation to return the amount left in budget
    return budget - total_spending