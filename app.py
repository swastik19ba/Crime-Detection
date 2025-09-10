# app.py
import streamlit as st
import pickle
import numpy as np

# Load model
with open('crime_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("Chicago Crime Type Predictor 🚔")

st.markdown("""
Enter the details below to predict the type of crime that might occur in a location:
- Based on **Latitude**, **Longitude**, **Time**, and **Date**
""")

# Input fields
lat = st.number_input("Latitude", min_value=41.0, max_value=42.0, value=41.881)
lon = st.number_input("Longitude", min_value=-88.0, max_value=-87.0, value=-87.623)
hour = st.slider("Hour of Day (0–23)", 0, 23, 12)
day = st.selectbox("Day of Week", options=list(range(7)), format_func=lambda x: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][x])
month = st.slider("Month", 1, 12, 7)

# Predict
if st.button("Predict Crime Type"):
    features = np.array([[lat, lon, hour, day, month]])
    prediction = model.predict(features)
    st.success(f"🚨 Predicted Crime Type: **{prediction[0]}**")