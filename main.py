
import requests

# Open-Meteo API URLs
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# Convert weather codes into readable descriptions
def get_weather_description(code):
    weather_codes = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Slight Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Violent Rain Showers",
        95: "Thunderstorm"
    }

    return weather_codes.get(code, "Unknown Weather")


# Search for a city and get its coordinates
def get_city_coordinates(city):
    try:
        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(
            GEOCODING_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if not data.get("results"):
            print("Error: City not found.")
            return None

        city_data = data["results"][0]

        return {
            "name": city_data["name"],
            "country": city_data.get("country", "Unknown"),
            "latitude": city_data["latitude"],
            "longitude": city_data["longitude"]
        }

    except requests.exceptions.Timeout:
        print("Error: API request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Check your internet connection.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        print("API Request Error:", error)

    except ValueError:
        print("Error: Invalid JSON response.")

    return None


# Fetch weather information from the API
def fetch_weather(latitude, longitude):
    try:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "is_day",
                "precipitation",
                "weather_code",
                "wind_speed_10m"
            ]
        }

        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("Error: Weather API timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to weather API.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

    except ValueError:
        print("Error: Unable to parse JSON response.")

    return None


# Display weather information
def display_weather(city, weather_data):
    current = weather_data.get("current")

    if not current:
        print("Error: Current weather data is unavailable.")
        return None

    temperature = current.get("temperature_2m")
    humidity = current.get("relative_humidity_2m")
    feels_like = current.get("apparent_temperature")
    wind_speed = current.get("wind_speed_10m")
    weather_code = current.get("weather_code")

    print("\nWEATHER REPORT")
    print(f"City: {city['name']}, {city['country']}")
    print(f"Temperature: {temperature} °C")
    print(f"Feels Like: {feels_like} °C")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} km/h")
    print(f"Weather: {get_weather_description(weather_code)}")

    return temperature


# Filter weather based on temperature
def filter_weather(temperature):
    print("\nTEMPERATURE FILTER ")

    if temperature >= 35:
        print("Result: Very Hot Weather")

    elif temperature >= 25:
        print("Result: Warm Weather")

    elif temperature >= 15:
        print("Result: Pleasant Weather")

    else:
        print("Result: Cold Weather")


# Main application
def main():

    city = input("\nEnter city name: ").strip()

    if not city:
        print("Error: City name cannot be empty.")
        return

    # Step 1: Get city coordinates
    location = get_city_coordinates(city)

    if location is None:
        return

    print("\nCity found successfully!")

    # Step 2: Fetch weather information
    weather_data = fetch_weather(
        location["latitude"],
        location["longitude"]
    )

    if weather_data is None:
        return

    # Step 3: Display weather information
    temperature = display_weather(location, weather_data)

    # Step 4: Apply filtering logic
    if temperature is not None:
        filter_weather(temperature)


if __name__ == "__main__":
    main()
