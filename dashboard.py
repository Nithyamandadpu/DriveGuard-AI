
import streamlit as st
import pandas as pd
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="DriveGuard AI",
    page_icon="🚗",
    layout="wide"
)

# Load trained model
MODEL_PATH = "models/driveguard_model.pkl"

st.title("🚗 DriveGuard AI")
st.subheader("AI-Powered Vehicle Health Monitoring System")

if not os.path.exists(MODEL_PATH):
    st.error("AI model not found. Run train_model.py first.")
    st.stop()

model = joblib.load(MODEL_PATH)

st.success("AI Model Loaded Successfully!")

st.markdown("---")
st.header("Enter Vehicle Sensor Readings")

# Sensor inputs
col1, col2 = st.columns(2)

with col1:
    engine_temp = st.number_input(
        "Engine Temperature (°C)",
        min_value=0.0,
        max_value=200.0,
        value=90.0
    )

    rpm = st.number_input(
        "Engine RPM",
        min_value=0,
        max_value=10000,
        value=2500
    )

    oil_pressure = st.number_input(
        "Oil Pressure",
        min_value=0.0,
        max_value=150.0,
        value=40.0
    )

with col2:
    fuel_rate = st.number_input(
        "Fuel Rate",
        min_value=0.0,
        max_value=50.0,
        value=8.0
    )

    vibration = st.number_input(
        "Vibration",
        min_value=0.0,
        max_value=20.0,
        value=2.0
    )

# Prediction button
if st.button("Analyze Vehicle Health", type="primary"):

    sensor_data = pd.DataFrame([{
        "engine_temp": engine_temp,
        "rpm": rpm,
        "oil_pressure": oil_pressure,
        "fuel_rate": fuel_rate,
        "vibration": vibration
    }])

    prediction = model.predict(sensor_data)[0]

    st.markdown("---")
    st.header("Vehicle Health Analysis")

    if prediction == -1:
        st.error("⚠️ UNUSUAL SENSOR PATTERN DETECTED!")
        st.write(
            "The AI model has identified an unusual combination "
            "of sensor readings. Further inspection is recommended."
        )
    else:
        st.success("✅ NO UNUSUAL PATTERN DETECTED")
        st.write(
            "The AI model did not identify an unusual pattern "
            "in the submitted readings."
        )

    st.subheader("Current Sensor Readings")
    st.dataframe(sensor_data, use_container_width=True)

    st.bar_chart(sensor_data.T)
        # Download sensor report
    csv = sensor_data.to_csv(index=False)

    st.download_button(
        label="Download Sensor Report",
        data=csv,
        file_name="driveguard_sensor_report.csv",
        mime="text/csv"
    )

st.markdown("---")
st.caption("DriveGuard AI | Educational Machine Learning Prototype")
