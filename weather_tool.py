# weather_tool.py
import requests
from config import WEATHER_API_KEY

CITY_MAP = {
    "hà nội": "Hanoi",
    "ha noi": "Hanoi",
    "hcm": "Ho Chi Minh",
    "hồ chí minh": "Ho Chi Minh",
    "ho chi minh": "Ho Chi Minh",
}

def get_weather(city_input: str, date: str) -> str:
    """Gọi WeatherAPI để lấy dữ liệu"""
    city = CITY_MAP.get(city_input.lower(), city_input.capitalize())

    if date == "tomorrow":
        endpoint = f"http://api.weatherapi.com/v1/forecast.json?key={WEATHER_API_KEY}&q={city}&days=2&aqi=no&alerts=no"
    else:
        endpoint = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}&aqi=no"

    r = requests.get(endpoint, timeout=10)
    if r.status_code != 200:
        return f"Weather API error: {r.text}"

    data = r.json()

    if date == "tomorrow":
        forecast = data["forecast"]["forecastday"][1]["day"]
        return f"Ngày mai ở {city}: {forecast['avgtemp_c']}°C, {forecast['condition']['text']}"
    else:
        current = data["current"]
        return f"Hiện tại ở {city}: {current['temp_c']}°C, {current['condition']['text']}"
