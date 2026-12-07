import bleach
from flask import Flask, render_template, request, redirect, url_for
from Expenses.expense_service import add_expense, get_expenses
from Analysis.analysis_service import calculate_total_spending, largest_category
from Budget.budget_service import get_monthly_budget, calculate_remaining_budget, update_budget
from Forecast.forecast_service import generate_forecast, forecast_status
from AI.AI_service import ask_budget_coach
import markdown
import bleach
from markupsafe import Markup

app = Flask(__name__)

ALLOWED_TAGS = list(bleach.sanitizer.ALLOWED_TAGS) + [
    "p", "h1", "h2", "h3", "h4", "ul", "ol", "li", "br", "hr", "pre", "code"
]

@app.template_filter("md")
def md_filter(text):
    html = markdown.markdown(text, extensions=["extra", "nl2br"])
    return Markup(bleach.clean(html, tags=ALLOWED_TAGS))

@app.route("/")
def dashboard():
    #Finds all expenses that are in the database
    expenses = get_expenses()
    #Generate analytics based on stored expenses
    total_spending = calculate_total_spending(expenses)
    biggest_category = largest_category(expenses)
    monthly_budget = get_monthly_budget()
    remaining_budget = calculate_remaining_budget(monthly_budget,total_spending)
    forecast = generate_forecast(total_spending)
    #This will return the status of your budget (in budget/going over budget)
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

def ai_coach():
    response = None
    if request.method == "POST":
        question = request.form["question"]
        #Collect any financial data the AI will need in order to answer the question asked
        expenses = get_expenses()
        total_spending = calculate_total_spending(expenses)
        monthly_budget = get_monthly_budget()
        remaining_budget = calculate_remaining_budget(monthly_budget, total_spending)
        forecast = generate_forecast(total_spending)
        biggest_category = largest_category(expenses)
        #Send the question and required contextual information to the AI coach
        response = ask_budget_coach(question, total_spending, forecast, monthly_budget, remaining_budget, biggest_category)
    return render_template("ai_coach.html", response=response)

@app.route("/budget", methods=["GET", "POST"])

def budget():
    if request.method == "POST":
        amount = float(request.form["budget"])

        update_budget(amount)

        return redirect(url_for('dashboard'))

    return render_template("budget.html")

if __name__ == '__main__':
    app.run()
