import pandas as pd
import os
import streamlit as st

# File to store patient data
DB_FILE = "patients_db.csv"

# Initialize the CSV file if it doesn't exist
if not os.path.exists(DB_FILE):
    df = pd.DataFrame(
        columns=[
            "Patient ID",
            "Patient Name",
            "Age",
            "Gender",
            "Department",
            "Symptoms",
        ]
    )
    df.to_csv(DB_FILE, index=False)


# Helper functions to manage data
def load_data():
    return pd.read_csv(DB_FILE)


def save_data(df):
    df.to_csv(DB_FILE, index=False)


# --- Streamlit UI App ---
st.set_page_config(page_title="Hospital Patient Registration", layout="centered")
st.title("🏥 Hospital Patient Registration System")
st.write("Manage patient admissions, departments, and records seamlessly.")
st.markdown("---")

# 1. Registration Form Section
st.header("📋 Patient Registration Form")

with st.form(key="registration_form", clear_on_submit=True):
    # Fields
    patient_id = st.text_input("Patient ID *", placeholder="e.g., P101")
    patient_name = st.text_input("Patient Name *", placeholder="John Doe")
    age = st.number_input("Age", min_value=0, max_value=120, value=25, step=1)
    gender = st.radio("Gender", ["Male", "Female", "Other"], horizontal=True)
    department = st.selectbox(
        "Department",
        [
            "General Medicine",
            "Pediatrics",
            "Cardiology",
            "Neurology",
            "Orthopedics",
            "Dermatology",
        ],
    )
    symptoms = st.text_area(
        "Symptoms", placeholder="Describe the symptoms here..."
    )

    # Register Button inside the form
    register_submit = st.form_submit_button(label="➕ Register Patient")

if register_submit:
    if not patient_id.strip() or not patient_name.strip():
        st.error("❌ Patient ID and Patient Name are required fields!")
    else:
        df = load_data()
        # Check if Patient ID already exists
        if str(patient_id) in df["Patient ID"].astype(str).values:
            st.warning(
                f"⚠️ Patient ID '{patient_id}' already exists. Please use a unique ID."
            )
        else:
            # Append new record
            new_record = {
                "Patient ID": patient_id.strip(),
                "Patient Name": patient_name.strip(),
                "Age": int(age),
                "Gender": gender,
                "Department": department,
                "Symptoms": symptoms.strip(),
            }
            df = pd.concat([df, pd.DataFrame([new_record])], ignore_index=True)
            save_data(df)
            st.success(
                f"✅ Patient '{patient_name}' successfully registered under ID {patient_id}!"
            )

st.markdown("---")

# 2. View and Actions Section
st.header("🔍 Patient Records & Management")

# View Patients Button
if st.button("🔄 View / Refresh Patients List", type="secondary"):
    st.rerun()

df_current = load_data()

if not df_current.empty:
    # Display the table
    st.dataframe(df_current, use_container_width=True)

    st.markdown("### 🗑️ Delete a Record")
    # Delete Patient Functionality
    delete_id = st.selectbox(
        "Select Patient ID to Delete", options=df_current["Patient ID"].values
    )

    if st.button("❌ Delete Patient", type="primary"):
        df_current = df_current[df_current["Patient ID"] != delete_id]
        save_data(df_current)
        st.success(f"🗑️ Patient with ID '{delete_id}' has been removed.")
        st.rerun()
else:
    st.info("ℹ️ No patients currently registered in the system.")