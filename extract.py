import requests

def extract_weather_data():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 48.8566,
        "longitude": 2.3522,
        "hourly": "temperature_2m,precipitation,windspeed_10m,relativehumidity_2m,apparent_temperature",
        "timezone": "Europe/Paris",
        "past_days": 7,
        "forecast_days": 7
    }
    response = requests.get(url, params=params)
    data = response.json()
    print("✅ Data extracted successfully!")
    return data

if __name__ == "__main__":
    data = extract_weather_data()
    print(data)