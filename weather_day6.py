"""
Day 6 Milestone: Reusable Weather Module
- Fetches current weather for any latitude/longitude from Open-Meteo.
- Returns a structured dictionary instead of only printing.
- Guards against HTTP, JSON, network, and missing-key errors.
"""

"""
Day 8 Milestone: Resilient Weather Module
- Raises a custom WeatherError with clear, user-friendly messages on failure.
"""

import requests

# URL = "https://api.open-meteo.com/v1/forecast"
URL = "https://open-meteo.test" 

class WeatherError(Exception):
    """Raised when weather data cannot be fetched or parsed."""

def get_weather(lat=12.9716, lon=77.5946, api_url=URL):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "Asia/Kolkata",
    }

    try:
        response = requests.get(api_url, params=params, timeout=5)
        response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)

        data = response.json()
        current = data["current"]
        units = data["current_units"]

        return {
            "time": current["time"],
            "temperature": f"{current['temperature_2m']} {units['temperature_2m']}",
            "humidity": f"{current['relative_humidity_2m']} {units['relative_humidity_2m']}",
            "wind_speed": f"{current['wind_speed_10m']} {units['wind_speed_10m']}",
        }

    
    except requests.exceptions.HTTPError as http_err:
        raise WeatherError(f"HTTP error occurred: {http_err}")
    except requests.exceptions.JSONDecodeError as json_err:
        raise WeatherError(f"JSON decode error occurred: {json_err}")
    except requests.exceptions.ConnectionError as conn_err:
        raise WeatherError(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        raise WeatherError(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        raise WeatherError(f"Something went wrong with the request: {req_err}")
    except KeyError as key_err:
        raise WeatherError(f"Missing expected key in response: {key_err}")
    
if __name__ == "__main__":
    # Example usage of the get_weather function
    try:
        weather_data = get_weather()
        print(f"Bengaluru Weather ({weather_data['time']}):")
        print(f"Temperature: {weather_data['temperature']}")
        print(f"Relative Humidity: {weather_data['humidity']}")
        print(f"Wind Speed: {weather_data['wind_speed']}")
    except WeatherError as err:
        print(f"Error fetching weather data: {err}")
