from datetime import datetime

def generate_forecast(total_spending):
    today = datetime.now()
    day_of_month = today.day
    daily_average = total_spending / day_of_month
    forecast = daily_average * 30

    return round(forecast, 2)

def forecast_status(forecast,monthly_budget):
    if forecast > monthly_budget:
        return "Over Budget"
    return "Within Budget"