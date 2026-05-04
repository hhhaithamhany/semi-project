import streamlit as st
import numpy as np
import pickle

# load model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Customer Spending Predictor")

st.title("💰 Customer Yearly Spending Prediction")

st.write("Enter customer details to predict yearly spending:")

# Inputs
session_length = st.number_input("Avg. Session Length", value=30.0)
time_on_app = st.number_input("Time on App", value=12.0)
time_on_website = st.number_input("Time on Website", value=35.0)
membership = st.number_input("Length of Membership", value=4.0)

# Prediction
if st.button("Predict"):
    data = np.array([[session_length, time_on_app, time_on_website, membership]])
    prediction = model.predict(data)[0]

    st.success(f"💵 Predicted Yearly Spending: ${prediction:.2f}")