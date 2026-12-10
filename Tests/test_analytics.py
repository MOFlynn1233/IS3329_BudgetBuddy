from Analysis.analysis_service import (calculate_total_spending, largest_category)


def test_total_spending():

    expenses = [
        (1, 10.0, "Food", "Coffee"),
        (2, 20.0, "Food", "Lunch")
    ]

    result = calculate_total_spending(expenses)
    assert result == 30.0

def test_empty_expenses():
    assert (calculate_total_spending([]) == 0)


def test_largest_category():
    expenses = [
        (1, 50.0, "Food", "Dinner"),
        (2, 10.0, "Transport", "Bus")
    ]

    assert (largest_category(expenses) == "Food")