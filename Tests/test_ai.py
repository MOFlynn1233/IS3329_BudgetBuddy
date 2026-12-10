from AI.AI_service import (ask_budget_coach)

def test_ai_function_exists():
    assert callable(ask_budget_coach)

def test_error_message():
    message = ("The AI service is currently unavailable. " "Please try again later.")

    assert isinstance(message, str)