from datetime import datetime


def format_time(timestamp):
    """
    Convert Unix timestamp to 12-hour time.
    """
    return datetime.fromtimestamp(timestamp).strftime("%I:%M %p")


def format_visibility(visibility):
    """
    Convert visibility from meters to kilometers.
    """
    return f"{visibility / 1000:.1f} km"


def weather_emoji(icon_code):
    icons = {
        "01d": "☀️",
        "01n": "🌙",
        "02d": "🌤",
        "02n": "🌤",
        "03d": "☁️",
        "03n": "☁️",
        "04d": "☁️",
        "04n": "☁️",
        "09d": "🌧",
        "09n": "🌧",
        "10d": "🌦",
        "10n": "🌦",
        "11d": "⛈",
        "11n": "⛈",
        "13d": "❄️",
        "13n": "❄️",
        "50d": "🌫",
        "50n": "🌫",
    }

    return icons.get(icon_code, "🌍")


def format_day(date_string):
    """
    Convert:
    2026-07-01 12:00:00

    to

    Wed
    """
    date = datetime.strptime(
        date_string,
        "%Y-%m-%d %H:%M:%S"
    )

    return date.strftime("%a")