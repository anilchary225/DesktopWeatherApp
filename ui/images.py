import requests

from io import BytesIO

from PIL import Image, ImageTk

from config import ICON_URL


def get_weather_icon(icon_code):
    """
    Download and return a Tkinter PhotoImage
    for the given OpenWeather icon code.
    """

    try:
        icon_url = f"{ICON_URL}{icon_code}@2x.png"

        response = requests.get(
            icon_url,
            timeout=10
        )

        response.raise_for_status()

        image = Image.open(BytesIO(response.content))

        image = image.resize((100, 100))

        return ImageTk.PhotoImage(image)

    except requests.exceptions.RequestException:
        return None