# 🌤️ Weather App

A modern desktop Weather Application built with **Python** and **Tkinter** that provides real-time weather information and a 5-day weather forecast using the OpenWeatherMap API.

---

## 📸 Preview

> Add screenshots here after uploading them.

| Home Screen | Forecast |
|-------------|----------|
| ![Home](assets/home.png) | ![Forecast](assets/forecast.png) |

---

## ✨ Features

- 🌍 Search weather by city name
- 📍 Automatic current location detection
- 🌡️ Current temperature
- 🌡️ Feels Like temperature
- 💧 Humidity
- 🌬️ Wind Speed
- 🌫️ Visibility
- 📈 Atmospheric Pressure
- 🌅 Sunrise Time
- 🌇 Sunset Time
- ☁️ Weather Condition
- 🌤️ Weather Icons
- 📅 5-Day Weather Forecast
- 🔄 Celsius / Fahrenheit Toggle
- ❌ Error Handling
- ✅ Input Validation
- 🖥️ Desktop Application built using Tkinter
- 📦 Packaged as a standalone desktop app using PyInstaller

---

# 🛠️ Tech Stack

- Python
- Tkinter
- Requests
- Pillow (PIL)
- OpenWeatherMap API
- PyInstaller

---

# 📂 Project Structure

```
WeatherApp/
│
├── assets/
│
├── weather/
│   ├── __init__.py
│   ├── api.py
│   ├── converter.py
│   ├── forecast.py
│   ├── location.py
│   └── validator.py
│
├── ui/
│   ├── __init__.py
│   ├── app.py
│   ├── images.py
│   ├── styles.py
│   └── widgets.py
│
├── config.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/WeatherApp.git

cd WeatherApp
```

Create a virtual environment

```bash
python -m venv weather-app-env
```

Activate it

### Windows

```bash
weather-app-env\Scripts\activate
```

### macOS/Linux

```bash
source weather-app-env/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 API Key Setup

Create a free account at:

https://openweathermap.org/api

Create a file named

```
.env
```

Add your API key

```env
OPENWEATHER_API_KEY=YOUR_API_KEY
```

---

# ▶️ Run the Application

```bash
python main.py
```

---

# 📦 Build Desktop Application

Install PyInstaller

```bash
pip install pyinstaller
```

Build the application

```bash
pyinstaller --windowed --name WeatherApp main.py
```

The executable will be created inside

```
dist/
```

---

# 📷 Weather Information Displayed

Current Weather

- City
- Country
- Temperature
- Weather Condition
- Humidity
- Wind Speed
- Pressure
- Visibility
- Sunrise
- Sunset

Forecast

- Day
- Weather Icon
- Weather Description
- Temperature

---

# ⚙️ Environment Variables

```
OPENWEATHER_API_KEY=YOUR_API_KEY
```

---

# 📚 Python Modules Used

- tkinter
- requests
- pillow
- datetime
- os
- dotenv

---

# 📖 Future Improvements

- Hourly Forecast
- Air Quality Index (AQI)
- Weather Alerts
- Favorite Cities
- Weather History
- Dark Mode
- Multiple Language Support
- Maps Integration

---

# 🤝 Contributing

Contributions are welcome.

Fork the repository

Create a new branch

```bash
git checkout -b feature-name
```

Commit

```bash
git commit -m "Added new feature"
```

Push

```bash
git push origin feature-name
```

Create a Pull Request.

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Anil Chary**

- GitHub: https://github.com/YOUR_GITHUB_USERNAME
- LinkedIn: https://linkedin.com/in/YOUR_LINKEDIN_USERNAME

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.