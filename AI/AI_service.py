def ask_budget_coach(
        question,
        total_spending,
        forecast,
        budget,
        biggest_category
):

    if forecast > budget:
        difference = forecast - budget
        return (f"Based on your current spending patterns, you are projected to exceed your budget by €{difference:.2f}. Consider reducing your discretionary spending."
                f"Your biggest area of spending is {biggest_category}. which could be an area to review spending")

    if forecast > (budget * 0.8):
        return ("You are currently within budget, but your forecast spending is approaching your limit. Continue monitoring your expenses carefully.")

    return ("You are currently projected to remain within your monthly budget. Keep up the good spending habits.")
