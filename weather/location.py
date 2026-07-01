import requests


def get_current_city():
    """
    Detect the user's current city using ipinfo.io.
    """

    try:
        response = requests.get(
            "https://ipinfo.io/json",
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

        return data.get("city")

    except requests.exceptions.RequestException:
        return None