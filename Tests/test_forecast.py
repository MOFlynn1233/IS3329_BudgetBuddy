from Forecast.forecast_service import (forecast_status)

def test_forecast_within_budget():
    assert (forecast_status(500,800) == "Within Budget")

def test_forecast_over_budget():
    result = forecast_status(900,800)
    assert result == "Over Budget"