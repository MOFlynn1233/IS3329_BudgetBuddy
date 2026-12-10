from Budget.budget_service import (calculate_remaining_budget)

def test_remaining_budget():
    result = calculate_remaining_budget(800,200)

    assert result == 600

def test_budget_fully_used():
    assert (calculate_remaining_budget(500,500) == 0)


def test_budget_exceeded():
    assert (calculate_remaining_budget(500,600) == -100)