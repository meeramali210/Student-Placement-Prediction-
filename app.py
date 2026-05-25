import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Placement Predictor")

st.title("🎓 Student Placement Prediction App")

st.write("Enter student details below:")

# Input fields
cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.1)
iq = st.number_input("IQ", min_value=50, max_value=200)
skills = st.slider("Skills (1 to 10)", 1, 10)

if st.button("Predict Placement"):
    input_data = np.array([[cgpa, iq, skills]])
    result = model.predict(input_data)[0]

    if result == 1:
        st.success("🎉 Student is LIKELY TO BE PLACED")
    else:
        st.error("⚠️ Student is NOT LIKELY TO BE PLACED")