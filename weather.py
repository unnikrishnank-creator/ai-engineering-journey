"""
Day 5 Milestone: REST APIs with requests
- Fetches live Bengaluru weather from Open-Meteo.
- Parses nested JSON response into readable output.
- Handles HTTP errors, timeouts, and connection failures gracefully.
"""
import requests

# URL = "https://open-meteo.com"
URL = "https://api.open-meteo.com/v1/forecast"


def get_bengaluru_weather(api_url):
    params = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "Asia/Kolkata",
    }

    try:
        response = requests.get(api_url, params=params, timeout=5)
        response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)

        # print(f"Status Code: {response.status_code}")

        data = response.json()
        # print(data)

        current = data["current"]
        units = data["current_units"]

        print(f"Bengaluru Weather ({current['time']}):")
        print(f"Temperature: {current['temperature_2m']} {units['temperature_2m']}")
        print(f"Relative Humidity: {current['relative_humidity_2m']} {units['relative_humidity_2m']}")
        print(f"Wind Speed: {current['wind_speed_10m']} {units['wind_speed_10m']}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"Something went wrong with the request: {req_err}")

# 1. Test with the working URL
get_bengaluru_weather(URL)

# 2. Break it on purpose to verify error handling
print("\n--- Testing Broken Endpoint ---")
get_bengaluru_weather("https://open-meteo.com")
