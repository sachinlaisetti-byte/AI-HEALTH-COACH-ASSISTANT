import streamlit as st
import pandas as pd
import random

# --- 1. THE "POP-UP KILLER" CSS ---
st.set_page_config(page_title="Ultimate Health Coach", layout="wide")

st.markdown("""
    <style>
    header {visibility: hidden !important;}
    .stDeployButton {display:none !important;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .block-container {padding-top: 0rem;}
    </style>
    """, unsafe_allow_html=True)

# --- 2. THE KNOWLEDGE DATABASE ---
def get_premium_data(goal, diet):
    # Exercise Database
    exercises = {
        "Weight Loss": ["30m Cardio", "15m HIIT", "3x20 Air Squats", "3x10 Burpees"],
        "Muscle Gain": ["4x8 Bench Press", "4x10 Deadlifts", "3x12 Bicep Curls", "4x10 Squats"],
        "General Fitness": ["20m Yoga", "30m Brisk Walk", "3x15 Pushups", "3x30s Plank"]
    }
    
    # Detailed Meal Plans
    meals = {
        "Vegetarian": {"B": "Oats with nuts", "L": "Lentil soup & Salad", "D": "Paneer & Veggie Stir-fry"},
        "Non-Veg": {"B": "Boiled Eggs & Toast", "L": "Grilled Chicken & Rice", "D": "Fish with Asparagus"},
        "Vegan": {"B": "Smoothie Bowl", "L": "Chickpea Salad", "D": "Tofu with Quinoa"},
        "Keto": {"B": "Avocado & Bacon", "L": "Steak with Butter", "D": "Cheesy Chicken Salad"}
    }
    
    # Sleep Schedule
    sleep = "10:30 PM to 6:30 AM (8 Hours - Focus on Deep Sleep)"
    
    # Advice
    advice = [
        "Drink 500ml water immediately after waking up.",
        "Avoid screens 1 hour before your scheduled sleep.",
        "Walk for 10 minutes after every meal.",
        "Include a source of protein in every meal."
    ]

    return {
        "workout": exercises.get(goal, exercises["General Fitness"]),
        "diet": meals.get(diet, meals["Vegetarian"]),
        "sleep": sleep,
        "advice": random.sample(advice, 2)
    }

# --- 3. THE APP INTERFACE ---
st.title("🏃‍♂️ Your Personal AI Health Coach")

# Plan Selector
plan = st.sidebar.radio("PLAN ACCESS", ["FREE PLAN", "PREMIUM PLAN"])

with st.sidebar:
    st.divider()
    age = st.number_input("Age", 1, 120, 25)
    weight = st.number_input("Weight (kg)", 20.0, 200.0, 70.0)
    height = st.number_input("Height (cm)", 100.0, 250.0, 175.0)
    goal = st.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "General Fitness"])
    diet_pref = st.selectbox("Diet Preference", ["Vegetarian", "Non-Veg", "Vegan", "Keto"])

# Calculations
bmi = round(weight / ((height/100)**2), 1)

# --- 4. CONTENT RENDERING ---
if plan == "FREE PLAN":
    st.header("🔓 Free Dashboard")
    st.metric("BMI Score", bmi)
    st.info("Upgrade to PREMIUM for Diet, Exercise, and Sleep schedules.")

else:
    st.header("💎 Premium Coaching Plan")
    data = get_premium_data(goal, diet_pref)
    
    # Layout for Plan
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🍳 Nutrition (Meal Plan)")
        st.write(f"**Breakfast:** {data['diet']['B']}")
        st.write(f"**Lunch:** {data['diet']['L']}")
        st.write(f"**Dinner:** {data['diet']['D']}")
        
        st.markdown("### 🌙 Sleep Schedule")
        st.success(data['sleep'])

    with col2:
        st.markdown("### 🏋️ Exercises")
        for ex in data['workout']:
            st.write(f"- {ex}")
            
        st.markdown("### 💡 Daily Health Advice")
        for tip in data['advice']:
            st.warning(tip)

# --- 5. PROGRESS ---
st.divider()
steps = st.slider("Steps Progress", 0, 10000, 5000)
st.progress(steps / 10000)