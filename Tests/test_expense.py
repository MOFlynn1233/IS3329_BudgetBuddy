from Expenses.expense_service import (get_expenses)

def test_get_expenses():
    expenses = get_expenses()

    assert expenses is not None