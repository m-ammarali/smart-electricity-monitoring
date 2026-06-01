import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import pickle
try:
    from ..utils.weather_fetcher import get_temp_humidity
except ImportError:
    from utils.weather_fetcher import get_temp_humidity

with open('D:\\smart-electricity-monitoring\\prediction_model\\prophet_model.pkl', 'rb') as f:
    model = pickle.load(f)

def predict_usage(day, month, year=2026, hour=None, minute=None, second=None):

    weather = get_temp_humidity(year=year, month=month, day=day, hour=hour)

    if hour is None:
        dt = pd.Timestamp(
        year=year,
        month=month,
        day=day,
        )
    else:
        dt = pd.Timestamp(
            year=year,
            month=month,
            day=day,
            hour=hour,
            minute=minute or 0,
            second=second or 0
        )


    future = pd.DataFrame({
        "ds": [dt]
    })

    future['temp'] = weather['temp']
    future['humidity'] = weather['humidity'] 

    forecast = model.predict(future)

    value = forecast["yhat"].iloc[0]

    return {
        "datetime": str(dt),
        "predicted_kwh": round(float(value), 2),
        "temperature": weather['temp'],
        "humidity": weather['humidity'],
        "weather_source": weather["source"]
    }
