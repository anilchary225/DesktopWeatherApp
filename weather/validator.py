def validate_city(city):
    """
    Validate the city entered by the user.
    """

    city = city.strip()

    if not city:
        return False, "Please enter a city."

    return True, ""


def validate_weather_response(data):
    """
    Validate the weather API response.
    """

    if "cod" in data and str(data["cod"]) != "200":
        return False, data.get("message", "Unable to fetch weather.")

    return True, ""


def validate_forecast_response(data):
    """
    Validate the forecast API response.
    """

    if "list" not in data:
        return False, "Forecast unavailable."

    return True, ""