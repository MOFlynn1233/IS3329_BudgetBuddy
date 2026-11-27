from Analysis.analysis_service import (calculate_total_spending)


def test_total_spending():

    expenses = [
        (1, 10.0, "Food", "Coffee"),
        (2, 20.0, "Food", "Lunch")
    ]

    result = calculate_total_spending(expenses)
    assert result == 30.0