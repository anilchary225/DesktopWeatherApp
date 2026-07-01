import tkinter as tk

from ui.styles import (
    TITLE_FONT,
    CITY_FONT,
    TEMP_FONT,
    TEXT_FONT,
    BUTTON_WIDTH
)


def create_header(parent):
    header = tk.Label(
        parent,
        text="🌤 Weather App",
        font=TITLE_FONT
    )
    header.pack(pady=20)
    return header


def create_search_section(parent, search_callback, toggle_callback):
    frame = tk.Frame(parent)
    frame.pack(pady=15)

    city_label = tk.Label(frame, text="Enter City:", font=TEXT_FONT)
    city_label.pack(anchor="w")

    city_entry = tk.Entry(frame, width=30, font=TEXT_FONT)
    city_entry.pack(pady=5)

    search_button = tk.Button(
        frame,
        text="Get Weather",
        width=BUTTON_WIDTH,
        command=search_callback
    )
    search_button.pack(pady=5)

    unit_button = tk.Button(
        frame,
        text="Switch to °F",
        width=BUTTON_WIDTH,
        command=toggle_callback
    )
    unit_button.pack()

    error_label = tk.Label(frame, text="", fg="red", font=TEXT_FONT)
    error_label.pack(pady=5)

    return {
        "frame": frame,
        "city_entry": city_entry,
        "search_button": search_button,
        "unit_button": unit_button,
        "error_label": error_label,
    }


def create_result_section(parent):
    frame = tk.Frame(parent)
    frame.pack(pady=10)

    icon = tk.Label(frame)
    icon.grid(row=0, column=0, columnspan=2)

    city = tk.Label(frame, text="City", font=CITY_FONT)
    city.grid(row=1, column=0, columnspan=2)

    temp = tk.Label(frame, text="0°C", font=TEMP_FONT)
    temp.grid(row=2, column=0, columnspan=2)

    fields = [
        ("humidity", "Humidity", 3, 0),
        ("wind", "Wind", 3, 1),
        ("condition", "Condition", 4, 0),
        ("feels", "Feels Like", 4, 1),
        ("pressure", "Pressure", 5, 0),
        ("visibility", "Visibility", 5, 1),
        ("country", "Country", 6, 0),
        ("sunrise", "Sunrise", 6, 1),
        ("sunset", "Sunset", 7, 0),
    ]

    widgets = {
        "frame": frame,
        "icon": icon,
        "city": city,
        "temp": temp,
    }

    for key, text, row, col in fields:
        lbl = tk.Label(frame, text=text, font=TEXT_FONT)
        if key == "sunset":
            lbl.grid(row=row, column=0, columnspan=2, pady=5)
        else:
            lbl.grid(row=row, column=col, sticky="w", padx=10, pady=3)
        widgets[key] = lbl

    return widgets


def create_forecast_section(parent):
    frame = tk.Frame(parent)
    frame.pack(pady=20)

    title = tk.Label(frame, text="5-Day Forecast", font=CITY_FONT)
    title.pack()

    separator = tk.Frame(frame, height=1, bd=1, relief="sunken")
    separator.pack(fill="x", padx=10, pady=(5, 10))

    list_frame = tk.Frame(frame)
    list_frame.pack(pady=5, fill="x", padx=15)
    for col in range(5):
        list_frame.grid_columnconfigure(col, weight=1)

    forecast_labels = []

    for i in range(5):
        label = tk.Label(
            list_frame,
            text="",
            font=("Arial", 14, "bold"),
            anchor="center",
            justify="center",
            width=14,
            pady=6,
        )
        label.grid(row=0, column=i, padx=8, pady=5, sticky="n")
        forecast_labels.append(label)

    return forecast_labels