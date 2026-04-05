import pandas as pd

def transform_weather_data(raw_data):
    hourly = raw_data["hourly"]

    df = pd.DataFrame({
        "timestamp": hourly["time"],
        "temperature_c": hourly["temperature_2m"],
        "feels_like_c": hourly["apparent_temperature"],
        "humidity_pct": hourly["relativehumidity_2m"],
        "precipitation_mm": hourly["precipitation"],
        "windspeed_kmh": hourly["windspeed_10m"]
    })

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.dropna()
    df["date"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour
    df["day_of_week"] = df["timestamp"].dt.day_name()

    # Add temperature category
    df["temp_category"] = pd.cut(
        df["temperature_c"],
        bins=[-10, 0, 10, 20, 30, 50],
        labels=["Freezing", "Cold", "Mild", "Warm", "Hot"]
    )

    print(f"✅ Data transformed successfully! {len(df)} records ready.")
    return df

if __name__ == "__main__":
    from extract import extract_weather_data
    raw = extract_weather_data()
    df = transform_weather_data(raw)
    print(df.head())