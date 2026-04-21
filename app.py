import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("Auto MPG Prediction App")

cylinders = st.number_input("Cylinders",3,8)
displacement = st.number_input("Displacement")
horsepower = st.number_input("Horsepower")
weight = st.number_input("Weight")
acceleration = st.number_input("Acceleration")
model_year = st.number_input("Model Year")
origin = st.number_input("Origin (1=USA, 2=Europe, 3=Japan)")

if st.button("Predict MPG"):
    input_data = np.array([[cylinders,displacement,horsepower,weight,acceleration,model_year,origin]])
    prediction = model.predict(input_data)
    st.success(f"Predicted MPG : {prediction[0]:.2f}")