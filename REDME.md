# Python API Integration & JSON Data Handling

## Project Overview

The **Python API Integration & JSON Data Handling** project demonstrates how Python applications communicate with external APIs and process JSON responses.

This project uses the Requests library to connect with the Open-Meteo Weather API, retrieve weather information for a given city, process JSON data, and display weather details.

It also includes temperature-based filtering and exception handling to manage API errors and connection problems.

## Objective

The main objective of this project is to understand API integration and JSON data handling using Python.

The project focuses on:

- Fetching data from external REST APIs.
- Sending HTTP GET requests using the Requests library.
- Parsing JSON responses.
- Extracting relevant information from API responses.
- Implementing search and filtering logic.
- Handling API errors and exceptions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Programming language |
| Requests | Sending HTTP requests |
| JSON | Processing API responses |
| Open-Meteo API | Weather data retrieval |
| VS Code | Code editor |
| Git & GitHub | Version control |

## API Used

**Open-Meteo Weather API**

Website: https://open-meteo.com/

The Open-Meteo API provides weather information such as:

- Temperature
- Relative humidity
- Apparent temperature
- Wind speed
- Weather conditions
- Precipitation

The project uses two API services:

1. Geocoding API – Finds geographical coordinates using a city name.
2. Weather Forecast API – Retrieves weather information using latitude and longitude.

## Project Structure

```text
Python_API_Integration/
│
├── main.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── api_script.png
    ├── weather_output.png
    └── temperature_filter.png
```

## Installation and Setup

### Prerequisites

- Python 3.x installed.
- Visual Studio Code or another Python IDE.
- Active internet connection.

### Step 1: Clone the Repository

```bash
git clone https://github.com/9021746805/task_2_Python_API_Integration.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Python-API-Integration-JSON
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python main.py
```

## Requirements File

The `requirements.txt` file contains:

```text
requests
```

## How to Use

1. Run the Python program.
2. Enter the city name when prompted.
3. The application searches for the city using the Geocoding API.
4. It retrieves the city's latitude and longitude.
5. The Weather API fetches the current weather information.
6. Python parses the JSON response.
7. Weather details are displayed in the terminal.
8. The temperature filtering function categorizes the weather.

## Sample Input

```text
Enter city name: Pune
```

## Sample Output

```text
========== WEATHER REPORT ==========

City: Pune, India
Temperature: 28.5 °C
Feels Like: 29.2 °C
Humidity: 55%
Wind Speed: 12.5 km/h
Weather: Partly Cloudy

====================================

========== TEMPERATURE FILTER ==========

Result: Warm Weather
```

*Note: The above output contains illustrative values. Actual results depend on live API data.*

## Features

### 1. API Integration
Uses the Requests library to communicate with external APIs.

### 2. JSON Parsing
Converts API responses into Python dictionaries using `response.json()`.

### 3. City Search
Searches for geographical coordinates using the city name.

### 4. Weather Information
Retrieves temperature, humidity, wind speed, and weather conditions.

### 5. Temperature Filtering
Categorizes weather into:
- Very Hot Weather
- Warm Weather
- Pleasant Weather
- Cold Weather

### 6. Exception Handling
Handles connection errors, timeouts, HTTP errors, and invalid JSON responses.

## Error Handling

| Error | Description |
|---|---|
| Connection Error | Handles internet connection problems. |
| Timeout Error | Handles delayed API responses. |
| HTTP Error | Handles unsuccessful HTTP responses. |
| JSON Error | Handles invalid JSON responses. |
| Invalid City | Displays a message when a city is not found. |
| Empty Input | Prevents empty city searches. |

## Learning Outcomes

Through this project, I learned:

- How APIs work and communicate with Python applications.
- How to fetch external data using HTTP GET requests.
- How to parse and process JSON responses.
- How to extract information from nested Python dictionaries.
- How to implement search and filtering operations.
- How to manage API errors using exception handling.
- How to work with real-world external data sources.

## Future Improvements

- Add a graphical user interface using Tkinter.
- Display a five-day weather forecast.
- Save weather information into CSV files.
- Add support for multiple city comparisons.
- Generate weather reports automatically.
- Build a Flask-based weather web application.

## Internship Task Details

**Task Name:** API Integration & JSON Data Handling

**Task Number:** Task 2

**Domain:** Python Development

**Project:** Weather Information Fetcher Using Python REST API

**Status:** Completed 

---

## Author

**Name:** Swapnil Narwade

**GitHub:**  https://github.com/9021746805/task_2_Python_API_Integration.git

**Project Domain:** Python Development

**Developed as part of a Python Development Internship.**
