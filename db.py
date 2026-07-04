import sqlite3

def get_connection():
    connect = sqlite3.connect("fitness.db")
    return connect

def create_tables():
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            workout_type TEXT,
            duration_mins INTEGER,
            steps INTEGER,
            calories INTEGER,
            notes TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            day_of_week TEXT,
            target_reps INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exercise_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exercise_id INTEGER,
            date TEXT,
            completed INTEGER
        )
    """)

    connect.commit()
    cursor.close()
    connect.close()