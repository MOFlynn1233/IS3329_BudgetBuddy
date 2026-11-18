from flask import (Flask, render_template, request, redirect)
from Expenses.expense_service import add_expense, get_expenses
from Analysis.analysis_service import calculate_total_spending, largest_category

app = Flask(__name__)


@app.route("/")
def dashboard():
    expenses = get_expenses()
    total_spending = calculate_total_spending(expenses)
    biggest_category = largest_category(expenses)
    return render_template("dashboard.html", expenses=expenses, total_spending=total_spending, biggest_category=biggest_category)

@app.route('/add-expense', methods=['GET', 'POST'])
def add_expense_page():
    if request.method == 'POST':
        amount = float(
            request.form['amount']
        )
        description = (
            request.form['description']
        )
        category = (
            request.form['category']
        )
        add_expense(amount, category, description)

        return redirect('/')

    return render_template(
        'add_expense.html'
    )

if __name__ == '__main__':
    app.run()
