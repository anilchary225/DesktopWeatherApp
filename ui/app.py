import tkinter as tk

from ui.widgets import (
    create_header,
    create_search_section,
    create_result_section,
    create_forecast_section,
)

from ui.styles import (
    WINDOW_TITLE,
    WINDOW_SIZE,
    WINDOW_RESIZABLE,
)

from weather.location import get_current_city
from weather.api import get_current_weather, get_forecast
from weather.validator import validate_city, validate_weather_response, validate_forecast_response
from weather.converter import format_time, format_visibility
from weather.forecast import extract_five_day_forecast
from ui.images import get_weather_icon


class WeatherApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.geometry(WINDOW_SIZE)
        self.root.resizable(
            WINDOW_RESIZABLE,
            WINDOW_RESIZABLE,
        )

        self.current_unit = "metric"
        self.last_city = None

        create_header(self.root)

        self.search = create_search_section(
            self.root,
            self.get_weather,
            self.toggle_unit,
        )

        self.result = create_result_section(self.root)
        self.forecast = create_forecast_section(self.root)

        city = get_current_city()
        if city:
            self.search["city_entry"].insert(0, city)
            self.get_weather()

    def toggle_unit(self):
        if self.current_unit == "metric":
            self.current_unit = "imperial"
            self.search["unit_button"].config(text="Switch to °C")
        else:
            self.current_unit = "metric"
            self.search["unit_button"].config(text="Switch to °F")

        if self.last_city:
            self.get_weather()

    def get_unit_symbol(self):
        return "°C" if self.current_unit == "metric" else "°F"

    def update_weather_icon(self, icon_code):
        photo = get_weather_icon(icon_code)

        if photo:
            self.result["icon"].config(image=photo)
            self.result["icon"].image = photo

    def update_forecast(self, forecast_json):
        valid, _ = validate_forecast_response(forecast_json)
        if not valid:
            return

        forecast = extract_five_day_forecast(forecast_json)
        unit_symbol = self.get_unit_symbol()

        for i, day in enumerate(forecast):
            self.forecast[i].config(
            text=(
                f"{day['day']}\n"
                f"{day['emoji']}\n"
                f"{day['description'].title()}\n"
                f"{day['temperature']}{unit_symbol}"
            )
        )

    def get_weather(self):
        city = self.search["city_entry"].get()

        valid, message = validate_city(city)
        if not valid:
            self.search["error_label"].config(text=message)
            return

        city = city.strip()
        self.last_city = city
        self.search["error_label"].config(text="")

        try:
            data = get_current_weather(city, self.current_unit)

            valid, message = validate_weather_response(data)
            if not valid:
                self.search["error_label"].config(text=message)
                return

            unit_symbol = self.get_unit_symbol()

            city_name = data["name"]
            country = data["sys"]["country"]
            temperature = round(data["main"]["temp"], 1)
            feels_like = round(data["main"]["feels_like"], 1)
            humidity = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            visibility = data["visibility"]
            wind_speed = data["wind"]["speed"]
            condition = data["weather"][0]["description"].title()
            sunrise = format_time(data["sys"]["sunrise"])
            sunset = format_time(data["sys"]["sunset"])

            self.result["city"].config(text=f"{city_name}, {country}")
            self.result["temp"].config(text=f"{temperature}{unit_symbol}")
            self.result["humidity"].config(text=f"Humidity : {humidity}%")
            self.result["wind"].config(text=f"Wind : {wind_speed} m/s")
            self.result["condition"].config(text=f"Condition : {condition}")
            self.result["feels"].config(text=f"Feels Like : {feels_like}{unit_symbol}")
            self.result["pressure"].config(text=f"Pressure : {pressure} hPa")
            self.result["visibility"].config(text=f"Visibility : {format_visibility(visibility)}")
            self.result["country"].config(text=f"Country : {country}")
            self.result["sunrise"].config(text=f"Sunrise : {sunrise}")
            self.result["sunset"].config(text=f"Sunset : {sunset}")

            self.update_weather_icon(data["weather"][0]["icon"])

            forecast_json = get_forecast(city, self.current_unit)

            self.update_forecast(forecast_json)

        except Exception as e:
            self.search["error_label"].config(text=str(e))

    def run(self):
        self.root.mainloop()