from Database.db import get_connection


def add_expense(
        amount,
        category,
        description):

    conn = get_connection()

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
