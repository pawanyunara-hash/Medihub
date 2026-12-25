
import streamlit as st

st.set_page_config(
    page_title="MediQueue AI",
    page_icon="🏥"
)

st.title("🏥 MediQueue AI")

st.subheader("Smart Hospital Appointment System")

st.write("Welcome to MediQueue AI!")

name = st.text_input("Patient Name")

age = st.number_input(
    "Patient Age",
    min_value=1,
    max_value=120
)

department = st.selectbox(
    "Select Department",
    ["Cardiology", "Neurology", "Dental", "ENT"]
)

if st.button("Register Patient"):
    if name.strip():
        st.success("Registration successful!")
        st.write("Patient:", name)
        st.write("Department:", department)
    else:
        st.error("Please enter your name.")
