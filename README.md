# Fitness Log 💪

A personal fitness tracker where I can log daily workouts, tick off my predefined exercises for each day, and visualise my consistency and progress over time.

## Demo
- Live URL: https://daiwik-fitness-log.streamlit.app
- Loom walkthrough: <add your loom link here after recording>

## How to Run
- Prerequisites: Python 3.11+
- Install: `pip install -r requirements.txt`
- Setup DB: `python init_db.py`
- Run: `streamlit run app.py`
- Open: http://localhost:8501

## Project Structure
- `app.py` — the Streamlit app (3 pages)
- `db.py` — database connection and table setup
- `init_db.py` — creates and seeds the database
- `queries.py` — all SQL queries
- `fitness.db` — SQLite database file

## Data Source
Personal workout data entered manually based on phone step counter and workout routine. 20+ entries across Push, Pull, Legs, Upper and Lower splits.

## Built With
- Python 3.11
- Streamlit
- SQLite
- pandas

## What I'd Add with 2 More Weeks
- Streak counter showing consecutive workout days
- Personal best tracking per exercise
- Progress photos section