import streamlit as st
import pandas as pd
import datetime
from queries import get_all_workouts, get_weekly_counts, get_consistency, get_avg_calories, get_todays_exercises
from db import get_connection

st.set_page_config(page_title="Fitness Log", page_icon="💪", layout="wide")

page = st.sidebar.selectbox("Navigate", ["Dashboard", "Today's Checklist", "Progress"])

if page == "Dashboard":
    st.title("💪 Fitness Log — Dashboard")
    consistency = get_consistency()
    workouts = get_all_workouts()
    total_workouts = len(workouts)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Workouts", total_workouts)
    col2.metric("Consistency (Last 30 days)", f"{consistency}%")
    col3.metric("Avg Duration", "60 mins")
    st.divider()
    st.subheader("Recent Workouts")
    df = pd.DataFrame(workouts, columns=["ID", "Date", "Type", "Duration (mins)", "Steps", "Calories", "Notes"])
    df = df.drop(columns=["ID"])
    st.dataframe(df, use_container_width=True)

elif page == "Today's Checklist":
    today = datetime.datetime.now().strftime("%A")
    st.title(f"✅ Today's Checklist — {today}")
    exercises = get_todays_exercises()
    if not exercises:
        st.info(f"🎉 It's {today} — Rest day! Recovery is part of the plan.")
    else:
        st.subheader("Your exercises for today:")
        connect = get_connection()
        cursor = connect.cursor()
        today_date = datetime.datetime.now().strftime("%Y-%m-%d")
        for exercise in exercises:
            ex_id = exercise[0]
            ex_name = exercise[1]
            target_reps = exercise[3]
            cursor.execute("SELECT completed FROM exercise_log WHERE exercise_id = ? AND date = ?", (ex_id, today_date))
            result = cursor.fetchone()
            already_done = result and result[0] == 1
            checked = st.checkbox(f"{ex_name} — {target_reps} reps", value=already_done, key=f"ex_{ex_id}")
            if checked and not already_done:
                cursor.execute("INSERT INTO exercise_log (exercise_id, date, completed) VALUES (?, ?, 1)", (ex_id, today_date))
                connect.commit()
            elif not checked and already_done:
                cursor.execute("DELETE FROM exercise_log WHERE exercise_id = ? AND date = ?", (ex_id, today_date))
                connect.commit()
        cursor.close()
        connect.close()
        st.divider()
        st.subheader("Log Today's Workout")
        date = st.date_input("Date")
        workout_type = st.selectbox("Workout Type", ["Push", "Pull", "Legs", "Upper", "Lower", "Rest"])
        duration = st.number_input("Duration (mins)", min_value=1, max_value=300, value=60)
        steps = st.number_input("Steps", min_value=0, value=5000)
        calories = st.number_input("Calories Burned", min_value=0, value=350)
        notes = st.text_input("Notes (optional)")
        if st.button("Log Workout"):
            connect = get_connection()
            cursor = connect.cursor()
            cursor.execute("INSERT INTO workouts (date, workout_type, duration_mins, steps, calories, notes) VALUES (?, ?, ?, ?, ?, ?)", (str(date), workout_type, duration, steps, calories, notes))
            connect.commit()
            cursor.close()
            connect.close()
            st.success("Workout logged! 💪")

elif page == "Progress":
    st.title("📈 Progress")
    st.subheader("Workouts Per Week")
    weekly = get_weekly_counts()
    if weekly:
        df_weekly = pd.DataFrame(weekly, columns=["Week", "Workouts"])
        st.bar_chart(df_weekly.set_index("Week"))
    st.divider()
    st.subheader("Avg Calories Burned by Workout Type")
    avg_cal = get_avg_calories()
    if avg_cal:
        df_cal = pd.DataFrame(avg_cal, columns=["Workout Type", "Avg Calories"])
        st.bar_chart(df_cal.set_index("Workout Type"))
    st.divider()
    st.subheader("All Workouts")
    workouts = get_all_workouts()
    df = pd.DataFrame(workouts, columns=["ID", "Date", "Type", "Duration (mins)", "Steps", "Calories", "Notes"])
    df = df.drop(columns=["ID"])
    st.dataframe(df, use_container_width=True)