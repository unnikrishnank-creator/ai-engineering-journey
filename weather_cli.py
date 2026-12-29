"""
Day 6 Milestone: Weather CLI Tool
- Supports --city (bengaluru | cherukolpuzha) and --save flags via argparse.
- Appends weather readings to weather_log.json when --save is passed.
"""

import argparse
import json
from weather_day6 import get_weather

LOG_FILE = "weather_log.json"

CITY_COORDINATES = {
    "bengaluru": (12.9716, 77.5946),
    "cherukolpuzha": (9.3678, 76.7367),
    "kochi": (9.9312, 76.2673)
}           

def append_to_log(entry, filename=LOG_FILE):
    try:
        with open(filename, "r") as file:
            log_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        log_data = []

    log_data.append(entry)

    with open(filename, "w") as file:
        json.dump(log_data, file, indent=4)

def main():
    parser = argparse.ArgumentParser(description="Fetch current weather for a specified city.")
    parser.add_argument("--city", type=str, choices=CITY_COORDINATES.keys(), default="bengaluru",
                        help="City to fetch weather for (default: bengaluru)")
    parser.add_argument("--save", action="store_true", help="Save the weather reading to a log file")

    args = parser.parse_args()

    lat, lon = CITY_COORDINATES[args.city]
    weather_data = get_weather(lat, lon)

    if weather_data:
        print(f"\n--- Weather Report for {args.city.capitalize()} ---")
        print(f"{args.city.capitalize()} Weather ({weather_data['time']}):")
        print(f"Temperature: {weather_data['temperature']}")
        print(f"Relative Humidity: {weather_data['humidity']}")
        print(f"Wind Speed: {weather_data['wind_speed']}")

        if args.save:
            weather_data = {
                "cityname": args.city.capitalize(),
                "time": weather_data["time"],
                "temperature": weather_data["temperature"],
                "humidity": weather_data["humidity"],
                "wind_speed": weather_data["wind_speed"]
            }
            append_to_log(weather_data)
            print(f"Weather data saved to {LOG_FILE}.")
    else:
        print("Failed to retrieve weather data.")

if __name__ == "__main__":
    main()