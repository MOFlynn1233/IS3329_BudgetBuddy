from Budget.budget_service import (calculate_remaining_budget)


def test_remaining_budget():
    result = calculate_remaining_budget(800,200)

    assert result == 600