import sqlite3
from db import get_connection, create_tables

def seed_data():
    create_tables()
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("DELETE FROM workouts")
    cursor.execute("DELETE FROM exercises")
    cursor.execute("DELETE FROM exercise_log")

    workouts = [
        ("2026-07-01", "Push", 60, 4500, 350, "Chest focused"),
        ("2026-07-02", "Pull", 55, 4000, 320, "Back focused"),
        ("2026-07-03", "Legs", 65, 5000, 400, "Quad focused"),
        ("2026-07-05", "Upper", 60, 4500, 360, ""),
        ("2026-07-06", "Lower", 60, 5000, 380, ""),
        ("2026-07-07", "Push", 60, 4600, 355, ""),
        ("2026-07-08", "Pull", 55, 4100, 325, ""),
        ("2026-07-09", "Legs", 65, 5100, 405, "Heavy squats"),
        ("2026-07-10", "Upper", 60, 4500, 360, ""),
        ("2026-07-11", "Lower", 60, 5000, 375, ""),
        ("2026-07-12", "Push", 60, 4700, 360, ""),
        ("2026-07-13", "Pull", 55, 4200, 330, ""),
        ("2026-07-14", "Legs", 65, 5200, 410, ""),
        ("2026-07-15", "Upper", 60, 4600, 365, ""),
        ("2026-07-16", "Lower", 60, 5100, 380, ""),
        ("2026-07-17", "Push", 60, 4800, 365, ""),
        ("2026-07-18", "Pull", 55, 4300, 335, ""),
        ("2026-07-19", "Legs", 65, 5300, 415, ""),
        ("2026-07-20", "Upper", 60, 4700, 370, ""),
        ("2026-07-21", "Lower", 60, 5200, 385, ""),
    ]

    cursor.executemany("""
        INSERT INTO workouts (date, workout_type, duration_mins, steps, calories, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, workouts)

    exercises = [
        ("Bench Press", "Monday", 10),
        ("Incline Dumbbell Press", "Monday", 12),
        ("Shoulder Press", "Monday", 10),
        ("Lateral Raises", "Monday", 15),
        ("Tricep Pushdown", "Monday", 15),
        ("Pull-ups", "Tuesday", 10),
        ("Barbell Row", "Tuesday", 10),
        ("Seated Cable Row", "Tuesday", 12),
        ("Face Pulls", "Tuesday", 15),
        ("Bicep Curls", "Tuesday", 12),
        ("Squats", "Wednesday", 10),
        ("Leg Press", "Wednesday", 12),
        ("Romanian Deadlift", "Wednesday", 10),
        ("Leg Curl", "Wednesday", 12),
        ("Calf Raises", "Wednesday", 20),
        ("Incline Bench Press", "Friday", 10),
        ("Lat Pulldown", "Friday", 12),
        ("Dumbbell Shoulder Press", "Friday", 10),
        ("Cable Row", "Friday", 12),
        ("Hammer Curls", "Friday", 12),
        ("Front Squats", "Saturday", 10),
        ("Bulgarian Split Squat", "Saturday", 10),
        ("Leg Extension", "Saturday", 12),
        ("Lying Leg Curl", "Saturday", 12),
        ("Standing Calf Raises", "Saturday", 20),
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