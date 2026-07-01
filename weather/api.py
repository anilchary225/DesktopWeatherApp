import requests

from config import API_KEY, BASE_URL, FORECAST_URL


def get_current_weather(city, unit="metric"):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": unit
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()


def get_forecast(city, unit="metric"):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": unit
    }

    response = requests.get(
        FORECAST_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()