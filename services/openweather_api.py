import requests
from datetime import datetime
from config import Config
from utils.tools import to_celsius, to_kmh

API_KEY = Config.API_KEY
API_QUERY = Config.API_QUERY

def get_weather():
    API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={API_QUERY}&appid={API_KEY}"

    try:
        response = requests.get(API_URL)
        data = response.json()

        weather = {
           "name": data.get("name"),
           "temp": to_celsius(data.get("main").get("temp")),
           # temp. odczuwalna
            "feels_like": to_celsius(data.get("main").get("feels_like")),
           # prędkosc wiatru
            "wind_speed":  to_kmh(data.get("wind").get("speed")),
           # wilgotność
             "humidity": data.get("main").get("humidity"),
           # ciśnienie
            "pressure": data.get("main").get("pressure"),
           # zachmurzenie
            "clouds": data.get("clouds").get("all"),
           # data pobrania informacji - dzienna i godzinowa#
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sunrise": datetime.fromtimestamp(data.get("sys").get("sunrise")).strftime("%Y-%m-%d %H:%M:%S"),
            "sunset": datetime.fromtimestamp(data.get("sys").get("sunset")).strftime("%Y-%m-%d %H:%M:%S")
        }

        return weather

    except Exception as e:
        print(e)

