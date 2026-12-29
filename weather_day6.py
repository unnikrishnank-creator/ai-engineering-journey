"""
Day 6 Milestone: Reusable Weather Module
- Fetches current weather for any latitude/longitude from Open-Meteo.
- Returns a structured dictionary instead of only printing.
- Guards against HTTP, JSON, network, and missing-key errors.
"""
import requests

URL = "https://api.open-meteo.com/v1/forecast"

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
            "cityname": "Bengaluru" if (lat, lon) == (12.9716, 77.5946) else "Cherukolpuzha" if (lat, lon) == (9.3678, 76.7367) else "Unknown",
            "time": current["time"],
            "temperature": f"{current['temperature_2m']} {units['temperature_2m']}",
            "humidity": f"{current['relative_humidity_2m']} {units['relative_humidity_2m']}",
            "wind_speed": f"{current['wind_speed_10m']} {units['wind_speed_10m']}",
        }

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.JSONDecodeError as json_err:
        print(f"JSON decode error occurred: {json_err}")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"Something went wrong with the request: {req_err}")
    except KeyError as key_err:
        print(f"Missing expected key in response: {key_err}")

    return None  # Return None to indicate failure 
    
if __name__ == "__main__":
    # Example usage of the get_weather function
    weather_data = get_weather()
    if weather_data:
        print(f"Bengaluru Weather ({weather_data['time']}):")
        print(f"Temperature: {weather_data['temperature']}")
        print(f"Relative Humidity: {weather_data['humidity']}")
        print(f"Wind Speed: {weather_data['wind_speed']}")
    else:
        print("Failed to retrieve weather data.")
