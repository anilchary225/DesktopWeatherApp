from weather.converter import format_day, weather_emoji


def extract_five_day_forecast(data):
    """
    Extract one forecast for each day from the
    OpenWeather 5-day / 3-hour forecast response.
    """

    forecast = []

    forecast_data = data["list"][::8]

    for item in forecast_data[:5]:

        forecast.append({
            "day": format_day(item["dt_txt"]),
            "temperature": round(item["main"]["temp"]),
            "emoji": weather_emoji(item["weather"][0]["icon"]),
            "description": item["weather"][0]["description"].title()
        })

    return forecast