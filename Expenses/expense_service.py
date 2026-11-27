from Database.db import get_connection


def add_expense(
        amount,
        category,
        description):

    conn = get_connection()

    #Insert a new expense into the database
    conn.execute(
        """
        INSERT INTO expenses
        (amount, category, description)

        VALUES (?, ?, ?)
        """,
        (
            amount,
            category,
            description
        )
    )

    conn.commit()

    conn.close()

#Gets all expenses for the dashboard to display
def get_expenses():

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT *
        FROM expenses
        """
    )

    expenses = cursor.fetchall()

    conn.close()

    return expenses
