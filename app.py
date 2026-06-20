import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------- PAGE CONFIG -------------------- #

st.set_page_config(
    page_title="HEAL N' LIVE",
    page_icon="🏥",
    layout="wide"
)

# -------------------- STYLING -------------------- #

st.markdown("""
<style>
.main-title {
    text-align: center;
    color: #0F766E;
    font-size: 3rem;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748B;
    font-size: 1.2rem;
}

.metric-card {
    padding: 15px;
    border-radius: 12px;
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
}
</style>
""", unsafe_allow_html=True)

# -------------------- CONSTANTS -------------------- #

OCCUPATIONS = [
    "Teacher",
    "Professor",
    "Lawyer",
    "Doctor",
    "Nurse",
    "Sales Representative",
    "Engineer",
    "Manager",
    "Other"
]

STEP_OPTIONS = {
    "Below 1,000": 500,
    "1,000 - 3,000": 2000,
    "3,000 - 5,000": 4000,
    "5,000 - 7,000": 6000,
    "7,000 - 10,000": 8500,
    "Above 10,000": 12000
}

HEIGHT_OPTIONS = {
    "Below 150 cm": 145,
    "150 - 165 cm": 158,
    "166 - 180 cm": 173,
    "181 - 195 cm": 188,
    "Above 195 cm": 200
}

WEIGHT_OPTIONS = {
    "Below 50 kg": 45,
    "50 - 60 kg": 55,
    "61 - 70 kg": 65,
    "71 - 80 kg": 75,
    "81 - 90 kg": 85,
    "91 - 100 kg": 95,
    "Above 100 kg": 110
}

SLEEP_OPTIONS = {
    "Less than 5 hours": 4,
    "5 - 6 hours": 5.5,
    "7 - 8 hours": 7.5,
    "9 - 10 hours": 9.5,
    "More than 10 hours": 11
}

# -------------------- FUNCTIONS -------------------- #

def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 1)


def get_bmi_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    return "Obese"


def calculate_health_score(bmi, sleep_hours, daily_steps):
    score = 0

    if 18.5 <= bmi < 25:
        score += 40
    elif bmi < 30:
        score += 25
    else:
        score += 10

    if 7 <= sleep_hours <= 8:
        score += 30
    elif 6 <= sleep_hours <= 9:
        score += 20
    else:
        score += 10

    if daily_steps >= 10000:
        score += 30
    elif daily_steps >= 7000:
        score += 20
    else:
        score += 10

    return score


def generate_recommendations(bmi, sleep_hours, daily_steps):
    recommendations = []

    if bmi < 18.5:
        recommendations.append(
            "Increase your intake of nutrient-rich foods."
        )
    elif bmi >= 25:
        recommendations.append(
            "Focus on balanced nutrition and regular physical activity."
        )

    if sleep_hours < 7:
        recommendations.append(
            "Aim for at least 7–8 hours of sleep every night."
        )
    elif sleep_hours > 9:
        recommendations.append(
            "Maintain a consistent sleep schedule for better recovery."
        )

    if daily_steps < 7000:
        recommendations.append(
            "Increase your daily activity and target at least 10,000 steps."
        )

    if not recommendations:
        recommendations.append(
            "Great job! Continue maintaining your healthy lifestyle."
        )

    return recommendations


def save_data(record):
    file_name = "health_records.csv"

    df = pd.DataFrame([record])

    if os.path.exists(file_name):
        df.to_csv(file_name, mode="a", header=False, index=False)
    else:
        df.to_csv(file_name, index=False)


def display_chart(bmi, sleep_hours, daily_steps):

    if 18.5 <= bmi <= 24.9:
        bmi_score = 100
    elif 25 <= bmi <= 29.9 or 17 <= bmi < 18.5:
        bmi_score = 70
    else:
        bmi_score = 40

    if 7 <= sleep_hours <= 8:
        sleep_score = 100
    elif 6 <= sleep_hours < 7 or 8 < sleep_hours <= 9:
        sleep_score = 70
    else:
        sleep_score = 40

    if daily_steps >= 10000:
        activity_score = 100
    elif daily_steps >= 7000:
        activity_score = 70
    else:
        activity_score = 40

    labels = ["BMI", "Sleep", "Activity"]
    scores = [bmi_score, sleep_score, activity_score]
    colors = ["#14B8A6", "#3B82F6", "#F59E0B"]

    fig, ax = plt.subplots(figsize=(7, 7))

    ax.pie(
        scores,
        labels=labels,
        colors=colors,
        autopct="%1.0f%%",
        startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 12, "fontweight": "bold"}
    )

    ax.set_title(
        "HEAL N' LIVE - Wellness Overview",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    ax.axis("equal")

    st.pyplot(fig)

# -------------------- HEADER -------------------- #

st.markdown(
    '<p class="main-title">🏥 HEAL N\' LIVE</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Personal Health Assessment System</p>',
    unsafe_allow_html=True
)

st.info(
    "This tool provides general wellness insights and is not a substitute for professional medical advice."
)

# -------------------- USER DETAILS -------------------- #

st.header("👤 Personal Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name")
    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

with col2:
    gender = st.selectbox(
        "Gender",
        ["Female", "Male", "Other"]
    )

    occupation = st.selectbox(
        "Occupation",
        OCCUPATIONS
    )

    if occupation == "Other":
        custom_occupation = st.text_input(
            "Enter your occupation"
        )

        if custom_occupation:
            occupation = custom_occupation.title()

# -------------------- HEALTH QUESTIONS -------------------- #

st.header("🩺 Health Assessment")

col1, col2 = st.columns(2)

with col1:
    step_choice = st.selectbox(
        "How many steps do you walk daily?",
        list(STEP_OPTIONS.keys())
    )

    sleep_choice = st.selectbox(
        "How many hours do you sleep daily?",
        list(SLEEP_OPTIONS.keys())
    )

with col2:
    height_choice = st.selectbox(
        "What is your height?",
        list(HEIGHT_OPTIONS.keys())
    )

    weight_choice = st.selectbox(
        "What is your weight?",
        list(WEIGHT_OPTIONS.keys())
    )

daily_steps = STEP_OPTIONS[step_choice]
sleep_hours = SLEEP_OPTIONS[sleep_choice]
height_cm = HEIGHT_OPTIONS[height_choice]
weight_kg = WEIGHT_OPTIONS[weight_choice]

# -------------------- REPORT -------------------- #

if st.button("Generate Health Report", use_container_width=True):

    bmi = calculate_bmi(weight_kg, height_cm)
    bmi_status = get_bmi_status(bmi)

    health_score = calculate_health_score(
        bmi,
        sleep_hours,
        daily_steps
    )

    recommendations = generate_recommendations(
        bmi,
        sleep_hours,
        daily_steps
    )

    record = {
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Occupation": occupation,
        "BMI": bmi,
        "BMI_Status": bmi_status,
        "Sleep_Hours": sleep_hours,
        "Daily_Steps": daily_steps,
        "Health_Score": health_score
    }

    save_data(record)

    st.header("📋 Health Assessment Report")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("BMI", bmi)

    with col2:
        st.metric("BMI Status", bmi_status)

    with col3:
        st.metric("Health Score", f"{health_score}/100")

    st.write(f"**Name:** {name}")
    st.write(f"**Age:** {age}")
    st.write(f"**Gender:** {gender}")
    st.write(f"**Occupation:** {occupation}")

    if health_score >= 80:
        st.success("🌟 Overall Status: Excellent")
    elif health_score >= 60:
        st.info("👍 Overall Status: Good")
    else:
        st.warning("⚠️ Overall Status: Needs Improvement")

    st.subheader("📊 Wellness Dashboard")

    display_chart(bmi, sleep_hours, daily_steps)

    st.subheader("💡 Recommendations")

    for recommendation in recommendations:
        st.success(recommendation)

    st.success("Your data has been saved successfully.")

    st.markdown("---")

    st.markdown(
        f"""
        <div style="
            text-align:center;
            padding:20px;
            border-radius:15px;
            background:linear-gradient(90deg, #14B8A6, #3B82F6);
            color:white;
        ">
            <h3>Thank you, {name}, for using HEAL N' LIVE! ❤️</h3>
            <p>Remember: Consistency is the key to a healthier lifestyle.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
