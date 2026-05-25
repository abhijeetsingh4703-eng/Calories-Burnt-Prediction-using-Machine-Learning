import streamlit as st
import requests

st.set_page_config(page_title="Calories Burnt Predictor", page_icon="🔥", layout="centered")

st.markdown("""
<style>
    .main {
        background-color: #0E1117;
        color: white;
    }
    .metric-card {
        background-color: #262730;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .metric-title {
        color: #ff4b4b;
        font-weight: 600;
        font-size: 18px;
    }
    .metric-value {
        font-size: 32px;
        font-weight: 800;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔥 Calories Burnt Predictor")
st.write("Track your fitness progress! Enter your workout details below to predict how many calories you burnt using our advanced XGBoost AI Model.")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Personal Details")
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age (Years)", min_value=10, max_value=100, value=25)
    height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0)
    weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=70.0)

with col2:
    st.subheader("🏃‍♂️ Workout Details")
    duration = st.number_input("Workout Duration (minutes)", min_value=1.0, max_value=300.0, value=60.0)
    heart_rate = st.number_input("Average Heart Rate (bpm)", min_value=50.0, max_value=220.0, value=120.0)
    
st.markdown("---")

if st.button("Predict Calories Burnt 🚀", use_container_width=True):
    payload = {
        "Gender": 0 if gender == "Male" else 1,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "Duration": duration,
        "Heart_Rate": heart_rate
    }
    
    with st.spinner('AI is analyzing your workout...'):
        try:
            response = requests.post("http://127.0.0.1:8000/predict", json=payload)
            if response.status_code == 200:
                calories = response.json()['estimated_calories_burnt']
                
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">TOTAL CALORIES BURNT</div>
                    <div class="metric-value">{calories:.1f} kcal 🔥</div>
                    <p style="color: #a0a0a0; margin-top: 10px;">Based on a {duration} minute workout.</p>
                </div>
                """, unsafe_allow_html=True)
                
                st.balloons()
            else:
                st.error("Error from API!")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the API. Make sure the FastAPI backend is running on http://127.0.0.1:8000")
