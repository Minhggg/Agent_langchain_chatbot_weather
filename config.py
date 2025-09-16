# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# API keys (lấy từ file .env)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
