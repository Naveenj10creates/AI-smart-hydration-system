import streamlit as st
from hydration_model import calculate_water_intake, calculate_reminder_intervals

st.set_page_config(page_title="AI Smart Hydration Reminder", page_icon="💧", layout="centered")

st.title("💧 AI Smart hydration system")
st.write("An intelligent system that personalizes your daily water intake.")

# Inputs
age = st.number_input("Enter your age", min_value=5, max_value=100, value=22)
weight = st.number_input("Enter your weight (kg)", min_value=20, max_value=200, value=70)
activity = st.selectbox("Select your activity level", ["Sedentary", "Light", "Active", "Very Active"])
temperature = st.slider("Today's temperature (°C)", min_value=10, max_value=45, value=30)

# Initialize session state variables
if "glasses_goal" not in st.session_state:
    st.session_state.glasses_goal = 0
if "progress" not in st.session_state:
    st.session_state.progress = 0

# Calculate hydration plan
if st.button("💦 Calculate My Hydration Plan"):
    daily_liters = calculate_water_intake(age, weight, activity, temperature)
    glasses, interval = calculate_reminder_intervals(daily_liters)

    st.session_state.glasses_goal = int(glasses)
    st.session_state.progress = 0  # Reset progress when recalculating the plan

    st.success(f"✅ You should drink around **{daily_liters} L** of water today.")
    st.info(f"That’s about **{int(glasses)} glasses (250ml each)**.")
    st.warning(f"💡 Reminder: Drink one glass every **{interval} minutes**.")

# Progress Tracker
if st.session_state.glasses_goal > 0:
    if st.button("🥤 I drank one glass"):
        if st.session_state.progress < st.session_state.glasses_goal:
            st.session_state.progress += 1

    percent = int((st.session_state.progress / st.session_state.glasses_goal) * 100)
    st.progress(percent)
    st.write(f"📊 Progress: {percent}% of your daily goal completed "
             f"({st.session_state.progress}/{st.session_state.glasses_goal} glasses)")
else:
    st.info("Please calculate your hydration plan first.")