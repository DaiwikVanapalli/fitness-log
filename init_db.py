import sqlite3
from db import get_connection, create_tables

def seed_data():
    create_tables()
    connect = get_connection()
    cursor = connect.cursor()

    workouts = [
        ("2026-06-01", "Gym", 45, 6000, 300, "Chest day"),
        ("2026-06-02", "Run", 30, 5000, 250, "Morning run"),
        ("2026-06-03", "Yoga", 40, 2000, 150, ""),
        ("2026-06-04", "Gym", 50, 7000, 350, "Leg day"),
        ("2026-06-05", "Run", 25, 4500, 200, ""),
        ("2026-06-07", "Gym", 45, 6500, 320, "Back day"),
        ("2026-06-08", "Yoga", 35, 2000, 140, ""),
        ("2026-06-09", "Run", 30, 5000, 240, "Evening run"),
        ("2026-06-10", "Gym", 60, 8000, 400, "Shoulder day"),
        ("2026-06-11", "Run", 20, 3500, 180, ""),
        ("2026-06-13", "Gym", 45, 6000, 310, "Chest day"),
        ("2026-06-14", "Yoga", 40, 2000, 150, ""),
        ("2026-06-15", "Run", 35, 5500, 260, ""),
        ("2026-06-16", "Gym", 50, 7000, 340, "Leg day"),
        ("2026-06-17", "Run", 30, 4800, 220, ""),
        ("2026-06-19", "Gym", 55, 7500, 370, "Back day"),
        ("2026-06-20", "Yoga", 40, 2000, 145, ""),
        ("2026-06-21", "Run", 25, 4000, 190, ""),
        ("2026-06-22", "Gym", 45, 6000, 300, "Chest day"),
        ("2026-06-23", "Run", 30, 5000, 240, ""),
    ]

    cursor.executemany("""
        INSERT INTO workouts (date, workout_type, duration_mins, steps, calories, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, workouts)

    exercises = [
        ("Push-ups", "Monday", 20),
        ("Squats", "Monday", 15),
        ("Plank", "Monday", 60),
        ("Pull-ups", "Wednesday", 10),
        ("Lunges", "Wednesday", 15),
        ("Crunches", "Friday", 20),
        ("Burpees", "Friday", 10),
    ]

    cursor.executemany("""
        INSERT INTO exercises (name, day_of_week, target_reps)
        VALUES (?, ?, ?)
    """, exercises)

    connect.commit()
    cursor.close()
    connect.close()
    print("Database seeded successfully!")

seed_data()