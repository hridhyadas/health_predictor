import streamlit as st
import re
from datetime import date

from database import (
    create_table,
    add_patient,
    get_patients,
    delete_patient,
    get_patient_by_id,
    update_patient
)

from predictor import predict_health

# Create database table
create_table()

# Page Title
st.title("🏥 Health Prediction App")

# ==========================
# Add Patient Form
# ==========================
with st.form("patient_form"):

    st.subheader("Add Patient")

    name = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        max_value=date.today()
    )

    email = st.text_input("Email Address")

    glucose = st.number_input(
        "Glucose",
        min_value=0.0,
        format="%.2f"
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=0.0,
        format="%.2f"
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=0.0,
        format="%.2f"
    )

    submit = st.form_submit_button("Save Patient")

# ==========================
# Save Patient
# ==========================
if submit:

    if not name.strip():
        st.error("Full Name is required")

    elif not re.match(
        r"^[\w\.-]+@[\w\.-]+\.\w+$",
        email
    ):
        st.error("Please enter a valid email address")

    else:

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        add_patient(
            name,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Patient Added Successfully")

        st.rerun()

# ==========================
# Display Patients
# ==========================
st.subheader("Patient Records")

patients = get_patients()

if patients.empty:
    st.info("No patient records found.")
else:

    st.dataframe(
        patients,
        use_container_width=True
    )

    st.divider()

st.subheader("Edit Patient")

if not patients.empty:

    edit_id = st.selectbox(
        "Select Patient To Edit",
        patients["id"],
        key="edit_patient"
    )

    patient = get_patient_by_id(edit_id)

    if patient:

        with st.form("edit_form"):

            edit_name = st.text_input(
                "Full Name",
                value=patient[1]
            )

            edit_dob = st.text_input(
                "Date of Birth",
                value=patient[2]
            )

            edit_email = st.text_input(
                "Email",
                value=patient[3]
            )

            edit_glucose = st.number_input(
                "Glucose",
                value=float(patient[4])
            )

            edit_haemoglobin = st.number_input(
                "Haemoglobin",
                value=float(patient[5])
            )

            edit_cholesterol = st.number_input(
                "Cholesterol",
                value=float(patient[6])
            )

            update_btn = st.form_submit_button(
                "Update Patient"
            )

        if update_btn:

            remarks = predict_health(
                edit_glucose,
                edit_haemoglobin,
                edit_cholesterol
            )

            update_patient(
                edit_id,
                edit_name,
                edit_dob,
                edit_email,
                edit_glucose,
                edit_haemoglobin,
                edit_cholesterol,
                remarks
            )

            st.success(
                "Patient Updated Successfully"
            )

            st.rerun()

    st.divider()

    st.subheader("Delete Patient")

    patient_id = st.selectbox(
        "Select Patient ID",
        patients["id"]
    )

    if st.button("Delete Selected Patient"):

        delete_patient(patient_id)

        st.success("Patient Deleted Successfully")

        st.rerun()

    from database import (
    create_table,
    add_patient,
    get_patients,
    delete_patient,
    get_patient_by_id,
    update_patient
)