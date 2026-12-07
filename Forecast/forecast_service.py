from datetime import datetime
import calendar

def generate_forecast(total_spending):

    today = datetime.now()

    day_of_month = today.day

    days_in_month = calendar.monthrange(today.year, today.month)[1]

    daily_average = (total_spending / day_of_month)

    forecast = (daily_average * days_in_month)

    return round(forecast,2)

def forecast_status(forecast, monthly_budget):
#Determines whether spending is projected to remain within budget
    if forecast > monthly_budget:
        return "Over Budget"
    return "Within Budget"