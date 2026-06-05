import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"

def get_weather(city):
    url = f"{BASE_URL}/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    
    if response.status_code == 404:
        print(f"City '{city}' not found.")
        return
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        return
    
    data = response.json()
    
    name = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].capitalize()
    wind = data["wind"]["speed"]
    
    print(f"\n{'='*40}")
    print(f"  {name}, {country}")
    print(f"{'='*40}")
    print(f"  Weather:    {description}")
    print(f"  Temp:       {temp}°C (feels like {feels_like}°C)")
    print(f"  Humidity:   {humidity}%")
    print(f"  Wind:       {wind} m/s")
    print(f"{'='*40}\n")

def get_forecast(city):
    url = f"{BASE_URL}/forecast?q={city}&appid={API_KEY}&units=metric&cnt=24"
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"Error fetching forecast.")
        return
    
    data = response.json()
    
    print(f"\n{'='*40}")
    print(f"  3-Day Forecast for {city.title()}")
    print(f"{'='*40}")
    
    seen_dates = []
    for item in data["list"]:
        date = item["dt_txt"].split(" ")[0]
        time = item["dt_txt"].split(" ")[1]
        
        if date not in seen_dates and time == "12:00:00":
            seen_dates.append(date)
            temp = item["main"]["temp"]
            desc = item["weather"][0]["description"].capitalize()
            print(f"  {date}: {temp}°C — {desc}")
    
    print(f"{'='*40}\n")

def main():
    print("=== Weather CLI ===\n")
    print("1. Current weather")
    print("2. 3-day forecast")
    print("0. Exit\n")
    
    while True:
        choice = input("Choose option: ").strip()
        
        if choice == "0":
            print("Goodbye!")
            break
        elif choice in ["1", "2"]:
            city = input("Enter city name: ").strip()
            if choice == "1":
                get_weather(city)
            else:
                get_forecast(city)
        else:
            print("Invalid option.\n")

if __name__ == "__main__":
    main()