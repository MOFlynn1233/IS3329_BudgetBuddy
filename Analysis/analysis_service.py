def calculate_total_spending(expenses):
    total = 0
    for expense in expenses:
        total += expense[1]

    return total