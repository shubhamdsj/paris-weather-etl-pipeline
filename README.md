# 🌦️ Paris Weather ETL Pipeline

An automated ETL (Extract, Transform, Load) data pipeline that fetches real-time weather data for Paris, transforms it using Python and Pandas, and loads it into a PostgreSQL database hosted on Railway.

## 📊 Pipeline Architecture

Open-Meteo API → Extract → Transform → Load → PostgreSQL (Railway)

## 🛠️ Tech Stack

- **Python** — Core pipeline logic
- **Pandas** — Data transformation and cleaning
- **SQLAlchemy** — Database connection and ORM
- **PostgreSQL** — Cloud database hosted on Railway
- **REST API** — Open-Meteo weather API (no API key required)

## 🗂️ Project Structure

- extract.py — Fetches raw weather data from API
- transform.py — Cleans and transforms the data
- load.py — Saves data to CSV and PostgreSQL
- pipeline.py — Runs the full ETL pipeline
- data/ — CSV output files
- .env — Environment variables (not committed)

## 📦 Dataset

- **Source:** Open-Meteo API (open-meteo.com)
- **Location:** Paris, France (48.8566°N, 2.3522°E)
- **Records:** 336 hourly records (14 days)
- **Columns:** timestamp, temperature_c, feels_like_c, humidity_pct, precipitation_mm, windspeed_kmh, date, hour, day_of_week, temp_category

## 🚀 How to Run

1. Clone the repository
2. Create virtual environment and activate it
3. Install dependencies — pip install requests pandas sqlalchemy psycopg2-binary python-dotenv
4. Add your database URL in .env file — DATABASE_URL=your_postgresql_url_here
5. Run the pipeline — python pipeline.py

## ✅ Output

- CSV file saved in data/ folder
- 336 records inserted into PostgreSQL database on Railway

## 👤 Author

**Shubham Mishra**
- LinkedIn: linkedin.com/in/shubhammishra-78a151197
- GitHub: github.com/shubhamdsj