# Weather CLI

A Python command-line app that fetches real-time weather data and 3-day forecasts using the OpenWeatherMap API.

## Features

- Current weather for any city
- Temperature, feels like, humidity, wind speed
- 3-day forecast
- Clean formatted output

## Usage

```bash
python weather.py
```

## Setup

1. Get a free API key from [openweathermap.org](https://openweathermap.org/api)
2. Replace `your_api_key_here` in `weather.py` with your key
3. Install dependencies:

```bash
pip install requests
```

## Example Output
========================================
Nairobi, KE
Weather:    Broken clouds
Temp:       19°C (feels like 18°C)
Humidity:   71%
Wind:       3.2 m/s

## Tech

- Python 3
- requests library
- OpenWeatherMap API