import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load(r"C:/Users/ranja/Fruad_Detection_Model/fraud_detection_model.pkl")

st.title("💡 Insurance Fraud Detection App")

# User inputs
age = st.number_input("Age", min_value=18, max_value=100, value=30)
gender = st.selectbox("Gender", ["M", "F"])
region = st.selectbox("Region", ["north", "south", "east", "west"])
policy_number = st.number_input("Policy Number", value=1001)
policy_tenure = st.slider("Policy Tenure (years)", 1, 20, 5)
annual_premium = st.number_input("Annual Premium", value=20000)
num_claims = st.slider("Number of Claims", 0, 10, 0)
claim_amount = st.number_input("Claim Amount", value=0)

# Convert categorical to numeric (simple encoding)
gender_enc = 1 if gender == "M" else 0
region_map = {"north": 0, "south": 1, "east": 2, "west": 3}

# Create input DataFrame
input_data = pd.DataFrame([{
    "age": age,
    "gender": gender_enc,
    "region": region_map[region],
    "policy_number": policy_number,
    "policy_tenure": policy_tenure,
    "annual_premium": annual_premium,
    "num_claims": num_claims,
    "claim_amount": claim_amount
}])

# Predict
if st.button("Predict Fraud"):
    prediction = model.predict(input_data)[0]
    result = "Fraudulent Claim 🚨" if prediction == 1 else "Legitimate Claim ✅"
    st.subheader(f"Prediction: {result}")
