from langchain.tools import tool
import os
import sys
from typing import Optional
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from prediction_model.predictor import predict_usage

@tool
def electricity_forecast(
    day:int,
    month:int,
    year:int=2026,
    hour:Optional[int]=None,
    minute:Optional[int]=None,
    second:Optional[int]=None
):
    """
    Predict electricity usage for a specific date and time. If hour is not provided, predicts daily consumption for that day using default year 2026. Always tell the source of weather data.
    """

    result = predict_usage(day, month, year, hour, minute, second)


    return f'''Predicted usage at {result['datetime']} is {result['predicted_kwh']} kWh and the Temperature will be 
    {result['temperature']} and Humidity {result['humidity']} and weather source is {result['weather_source']}'''