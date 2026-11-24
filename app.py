from flask import (Flask, render_template, request, redirect)
from Expenses.expense_service import add_expense, get_expenses
from Analysis.analysis_service import calculate_total_spending, largest_category
from Budget.budget_service import get_monthly_budget, calculate_remaining_budget
from Forecast.forecast_service import generate_forecast, forecast_status
from AI.AI_service import ask_budget_coach

app = Flask(__name__)

@app.route("/")
def dashboard():
    expenses = get_expenses()
    total_spending = calculate_total_spending(expenses)
    biggest_category = largest_category(expenses)
    monthly_budget = get_monthly_budget()
    remaining_budget = calculate_remaining_budget(monthly_budget,total_spending)
    forecast = generate_forecast(total_spending)
    status = forecast_status(forecast,monthly_budget)
    return render_template("dashboard.html",
                           expenses=expenses,
                           total_spending=total_spending,
                           biggest_category=biggest_category,
                           monthly_budget=monthly_budget,
                           remaining_budget=remaining_budget,
                           forecast=forecast,
                           status=status)

@app.route('/add-expense', methods=['GET', 'POST'])
def add_expense_page():
    if request.method == 'POST':
        amount = float(request.form['amount'])
        description = (request.form['description'])
        category = (request.form['category'])
        add_expense(amount, category, description)
        return redirect('/')
    return render_template('add_expense.html')

@app.route("/ai-coach",methods=["GET", "POST"])

@app.route(
    "/ai-coach",
    methods=["GET", "POST"]
)
def ai_coach():
    response = None
    if request.method == "POST":
        question = request.form["question"]
        expenses = get_expenses()
        total_spending = calculate_total_spending(expenses)
        monthly_budget = get_monthly_budget()
        forecast = generate_forecast(total_spending)
        biggest_category = largest_category(expenses)
        response = ask_budget_coach(
            question,
            total_spending,
            forecast,
            monthly_budget,
            biggest_category,
        )
    return render_template("ai_coach.html", response=response)

if __name__ == '__main__':
    app.run()
