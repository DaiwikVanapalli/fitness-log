from db import get_connection
import datetime

# Query 1 — all workouts
def get_all_workouts():
    import datetime
    current_month = datetime.datetime.now().strftime("%Y-%m")
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
    SELECT * FROM workouts 
    WHERE strftime('%Y-%m', date) = ?
    ORDER BY date ASC
""", (current_month,))
    rows = cursor.fetchall()
    connect.close()
    return rows

# Query 2 — weekly workout count
def get_weekly_counts():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT strftime('%W', date) as week, COUNT(*) as count
        FROM workouts
        GROUP BY week
        ORDER BY week
    """)
    rows = cursor.fetchall()
    connect.close()
    return rows

# Query 3 — consistency % (last 30 days)
def get_consistency():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT COUNT(DISTINCT date) 
        FROM workouts
        WHERE date >= date('now', '-30 days')
    """)
    active_days = cursor.fetchone()[0]
    connect.close()
    return round((active_days / 30) * 100, 1)

# Query 4 — avg calories by workout type
def get_avg_calories():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT workout_type, ROUND(AVG(calories), 1)
        FROM workouts
        GROUP BY workout_type
    """)
    rows = cursor.fetchall()
    connect.close()
    return rows

# Query 5 — today's exercises
def get_todays_exercises():
    today = datetime.datetime.now().strftime("%A")
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""
        SELECT * FROM exercises
        WHERE day_of_week = ?
    """, (today,))
    rows = cursor.fetchall()
    connect.close()
    return rows