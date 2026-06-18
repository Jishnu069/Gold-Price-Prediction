import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("lr.pkl", "rb") as file:
    model = pickle.load(file)

# App Title
st.title("🏆 Gold Price Prediction App")

st.write("Enter the year to predict the gold price.")

# User Input
year = st.number_input(
    "Year",
    min_value=2000,
    max_value=2100,
    value=2025,
    step=1
)

# Prediction Button
if st.button("Predict Gold Price"):
    
    # Convert input into model format
    input_data = np.array([[year]])
    
    # Make prediction
    prediction = model.predict(input_data)
    
    st.success(f"Predicted Gold Price for {year}: ₹ {prediction[0]:,.2f}")