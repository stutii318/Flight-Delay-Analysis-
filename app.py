import streamlit as st
import pandas as pd
import pickle
import numpy as np


with open('flight_delay_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("✈️ Flight Delay Predictor")
st.markdown("Enter your flight details to see the probability of a delay.")

# 2. Create Input Fields
col1, col2 = st.columns(2)

with col1:
    month = st.slider("Month", 1, 12, 5)
    day = st.slider("Day of Week (1=Mon, 7=Sun)", 1, 7, 3)
    hour = st.number_input("Departure Hour (0-23)", 0, 23, 12)

with col2:
    dist = st.number_input("Distance (miles)", 0, 5000, 800)
    # Note: For Airline/Origin, we use simplified placeholders for the demo
    carrier = st.selectbox("Airline", [0, 1, 2, 3], format_func=lambda x: f"Carrier Type {x}")
    origin = st.number_input("Origin Airport ID", 0, 300, 100)
    dest = st.number_input("Destination Airport ID", 0, 300, 150)

# 3. Prediction Button
if st.button("Predict Delay"):
    features = np.array([[month, day, hour, carrier, origin, dest, dist]])
    prediction = model.predict(features)
    prob = model.predict_proba(features)[0][1]
    
    if prediction[0] == 1:
        st.error(f"⚠️ High Risk of Delay! (Probability: {prob:.2%})")
    else:
        st.success(f"✅ Likely On-Time! (Probability of delay: {prob:.2%})")