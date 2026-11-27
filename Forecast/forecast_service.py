from datetime import datetime

def generate_forecast(total_spending):
    #Used to forecast future spending using the correct spending rate
    today = datetime.now()
    day_of_month = today.day
    daily_average = total_spending / day_of_month
    forecast = daily_average * 30

    return round(forecast, 2)

#The forecast figure is used here to determine if the user is likely to exceed their budget
def forecast_status(forecast,monthly_budget):
    if forecast > monthly_budget:
        return "Over Budget"
    return "Within Budget"