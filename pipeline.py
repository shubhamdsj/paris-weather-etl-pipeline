from extract import extract_weather_data
from transform import transform_weather_data
from load import load_to_csv, load_to_database

def run_pipeline():
    print("🚀 Starting ETL Pipeline...")
    raw = extract_weather_data()
    df = transform_weather_data(raw)
    load_to_csv(df)
    load_to_database(df)
    print("✅ Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()