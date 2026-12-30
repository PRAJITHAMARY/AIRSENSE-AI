
import streamlit as st
import pandas as pd
import sys
import os

sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from prediction_engine import predict_aqi
from aqi_utils import classify_aqi

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AIRSENSE-AI",
    page_icon="🌍",
    layout="wide"
)

# CUSTOM THEME
st.markdown("""
<style>
.stApp {
    background-color: #15171C;
    color: #E9E4DA;
}
h1, h2, h3 {
    color: #C9A96E !important;
}
.stButton button {
    background-color: #C9A96E;
    color: #15171C;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("🌍 AIRSENSE-AI")
st.subheader("Intelligent Air Quality Prediction System")

st.markdown(
    "Predict Air Quality Index using machine learning "
    "and pollutant concentration data."
)

st.divider()

# CITY AND DATE
st.header("📍 Location & Date")

col1, col2 = st.columns(2)

cities = [
    "Ahmedabad", "Aizawl", "Amaravati", "Amritsar",
    "Bengaluru", "Bhopal", "Brajrajnagar", "Chandigarh",
    "Chennai", "Coimbatore", "Delhi", "Ernakulam",
    "Gurugram", "Guwahati", "Hyderabad", "Jaipur",
    "Jorapokhar", "Kochi", "Kolkata", "Lucknow",
    "Mumbai", "Patna", "Shillong", "Talcher",
    "Thiruvananthapuram", "Visakhapatnam"
]

with col1:
    city = st.selectbox("Select City", cities)

with col2:
    selected_date = st.date_input(
        "Select Date",
        value=pd.Timestamp("2020-06-15")
    )

# POLLUTANT INPUTS
st.divider()
st.header("🧪 Pollutant Concentrations")

pollutants = [
    "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3",
    "CO", "SO2", "O3", "Benzene", "Toluene", "Xylene"
]

pollutant_values = {}

cols = st.columns(3)

for i, pollutant in enumerate(pollutants):

    with cols[i % 3]:

        pollutant_values[pollutant] = st.number_input(
            pollutant,
            min_value=0.0,
            value=0.0,
            step=0.1,
            format="%.2f"
        )

# PREDICTION
st.divider()

if st.button("PREDICT AIR QUALITY"):

    month = selected_date.month

    if month in [12, 1, 2]:
        season = "Winter"
    elif month in [3, 4, 5]:
        season = "Summer"
    elif month in [6, 7, 8, 9]:
        season = "Monsoon"
    else:
        season = "Post-Monsoon"

    input_data = {
        **pollutant_values,
        "Year": selected_date.year,
        "Month": selected_date.month,
        "Day": selected_date.day,
        "DayOfWeek": selected_date.weekday(),
        "City": city,
        "Season": season
    }

    try:

        result = predict_aqi(
            pd.DataFrame([input_data])
        )

        predicted_aqi = float(
            result["Predicted_AQI"].iloc[0]
        )

        category_info = classify_aqi(predicted_aqi)

        st.success("AQI Prediction Completed!")

        st.metric(
            "Predicted Air Quality Index",
            f"{predicted_aqi:.2f}"
        )

        st.subheader(
            f"Air Quality: {category_info['category']}"
        )

        st.write(category_info["description"])

        st.caption(
            "This is a machine-learning estimate, "
            "not an official real-time AQI measurement."
        )

    except Exception as error:

        st.error(f"Prediction failed: {error}")

st.divider()

st.caption(
    "AIRSENSE-AI | Machine Learning Based Air Quality Analytics"
)


# MODEL INFORMATION
st.divider()

st.header("🤖 Model Information")

info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:
    st.metric("Model", "Hist Gradient Boosting")

with info_col2:
    st.metric("Test R² Score", "0.9152")

with info_col3:
    st.metric("Test MAE", "17.7407")

st.caption(
    "Model configuration: HGB_Conservative | "
    "Historical test-set performance. "
    "Predictions are estimates, not official AQI measurements."
)
