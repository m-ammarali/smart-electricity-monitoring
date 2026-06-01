import requests
from datetime import datetime

API_KEY = "f364443f282241ff8bb142431260305"


def seasonal_weather_estimator(month, hour=12):
    """
    Fallback when API forecast range is exceeded.
    """

    monthly_temp = {
        1: 14, 2: 18, 3: 24, 4: 31,
        5: 37, 6: 40, 7: 36, 8: 35,
        9: 33, 10: 29, 11: 22, 12: 16
    }

    monthly_humidity = {
        1: 55, 2: 50, 3: 45, 4: 38,
        5: 35, 6: 42, 7: 68, 8: 72,
        9: 60, 10: 48, 11: 52, 12: 58
    }

    temp = monthly_temp.get(month, 25)
    hum = monthly_humidity.get(month, 50)

    if 12 <= hour <= 16:
        temp += 3
    elif 0 <= hour <= 5:
        temp -= 4

    return round(temp, 1), round(hum, 1)


def get_temp_humidity(
    day,
    month,
    year=2026,
    hour=None,   # None means date only
    location="Gujranwala",
    lat=None,
    lon=None,
    zip_code=None
):
    """
    If only date is given:
        returns daily avg temp + avg humidity

    If hour is also given:
        returns exact hourly temp + humidity
    """

    target_date = datetime(year, month, day)
    now = datetime.now()

    delta_days = (target_date.date() - now.date()).days

    # beyond weather api range
    if delta_days > 14:
        fallback_hour = 12 if hour is None else hour
        temp, hum = seasonal_weather_estimator(month, fallback_hour)

        return {
            "source": "seasonal_estimation",
            "mode": "daily" if hour is None else "hourly",
            "temp": temp,
            "humidity": hum
        }

    # query builder
    q = location

    if lat and lon:
        q = f"{lat},{lon}"
    elif zip_code:
        q = zip_code

    url = "http://api.weatherapi.com/v1/forecast.json"

    params = {
        "key": API_KEY,
        "q": q,
        "days": 14,
        "aqi": "no",
        "alerts": "no"
    }

    response = requests.get(url, params=params)
    data = response.json()

    target_str = f"{year}-{month:02d}-{day:02d}"

    for item in data["forecast"]["forecastday"]:

        # match date
        if item["date"] == target_str:

            # ----------------------------------
            # CASE 1: ONLY DATE PROVIDED
            # ----------------------------------
            if hour is None:

                return {
                    "source": "weatherapi",
                    "mode": "daily",
                    "temp": item["day"]["avgtemp_c"],
                    "humidity": item["day"]["avghumidity"]
                }

            # ----------------------------------
            # CASE 2: DATE + HOUR PROVIDED
            # ----------------------------------
            else:

                target_time = f"{target_str} {hour:02d}:00"

                for hr in item["hour"]:
                    if hr["time"] == target_time:

                        return {
                            "source": "weatherapi",
                            "mode": "hourly",
                            "temp": hr["temp_c"],
                            "humidity": hr["humidity"]
                        }

    # fallback
    fallback_hour = 12 if hour is None else hour
    temp, hum = seasonal_weather_estimator(month, fallback_hour)

    return {
        "source": "fallback",
        "mode": "daily" if hour is None else "hourly",
        "temp": temp,
        "humidity": hum
    }
