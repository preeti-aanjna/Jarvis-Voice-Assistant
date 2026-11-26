import requests
import os
from dotenv import load_dotenv

load_dotenv()

def getWeather(city):

    api_key = os.getenv("WEATHER_API_KEY")
    # print("API Key Loaded:", bool(api_key))

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    print("Status Code:", response.status_code)
    print("API Response:", response.json())

    data = response.json()

    if response.status_code == 200:

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]

        return f"Temperature in {city} is {temperature} degree Celsius with {description}"

    else:
        return data.get("message", "Unknown error")
# print("API Key Loaded:", bool(api_key))