def calculate_total_spending(expenses):
    total = 0
    for expense in expenses:
        total += expense[1]

    return total

def largest_category(expenses):
    #Store all spending totals by category
    categories = {}
    for expense in expenses:
        category = expense[2]
        amount = expense[1]

        if category not in categories:
            categories[category] = 0

        categories[category] += amount

    if not categories:
        return None
    #This will return the category that has the highest amount of spending in it
    return max(categories, key=categories.get)