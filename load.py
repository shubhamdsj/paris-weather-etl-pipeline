import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def load_to_csv(df):
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"data/weather_paris_{today}.csv"
    df.to_csv(filename, index=False)
    print(f"✅ Data saved to CSV: {filename}")

def load_to_database(df):
    database_url = os.getenv("DATABASE_URL")
    engine = create_engine(database_url)
    df.to_sql("weather_data", engine, if_exists="replace", index=False)
    print(f"✅ Data saved to PostgreSQL on Railway! {len(df)} records inserted.")

if __name__ == "__main__":
    from extract import extract_weather_data
    from transform import transform_weather_data
    raw = extract_weather_data()
    df = transform_weather_data(raw)
    load_to_csv(df)
    load_to_database(df)