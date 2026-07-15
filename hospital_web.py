import streamlit as st
import pandas as pd
from Hospital import *

st.set_page_config(page_title="SPSY Hospital Management System", layout="wide")
st.title("🩸SPSY HOSPITAL🚑")

#initalize issue
if "is_admin" not in st.session_state:
    st.session_state["is_admin"] = False

#ADMIN LOGIN
if not st.session_state["is_admin"]:
    st.subheader("🔐 Admin Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == st.secrets["admin"]["username"] and password == st.secrets["admin"]["password"]:
            st.session_state["is_admin"] = True
            st.success("Logged in as Admin!")
            st.rerun()
        else:
            st.error("Invalid username or password")
    st.stop()

st.sidebar.button(
    "Logout",
    on_click=lambda: st.session_state.update({"is_admin": False}),
)

menu = ["Dashboard", "Doctors", "Patients", "Appointments", "Billing"]
choice = st.sidebar.selectbox("Navigation", menu)

#Dashboard
if choice == "Dashboard":
    st.subheader("Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)
    doctors = get_doctors()
    patients = get_patients()
    appointments = get_appointments()
    bills = get_bills()

    col1.metric("Doctors", len(doctors))
    col2.metric("Patients", len(patients))
    col3.metric("Appointments", len(appointments))
    col4.metric("Bills", len(bills))

    st.divider()
    st.write("**Upcoming Appointments**")
    st.dataframe(appointments)

#Doctors
elif choice == "Doctors":
    st.subheader("Manage Doctors")
    tab1, tab2 = st.tabs(["Add Doctor", "View / Edit / Delete Doctors"])

    with tab1:
        if st.session_state["is_admin"]:
            with st.form("doctor_form"):
                name = st.text_input("Full Name")
                specialization = st.text_input("Specialization")
                contact = st.text_input("Contact Number")
                available_days = st.text_input("Available Days (e.g. Mon, Wed, Fri)")
                submit = st.form_submit_button("Add Doctor")
                if submit:
                    if name:
                        add_doctor(name, specialization, contact, available_days)
                        st.success(f"Doctor {name} added successfully!")
                    else:
                        st.error("Name cannot be empty!")
        else:
            st.warning("Admin access required to add doctors.")

    with tab2:
        doctors = get_doctors()
        for _, row in doctors.iterrows():
            with st.expander(f"🩺 {row['name']} ({row['specialization']})"):
                st.write(f"**Contact:** {row['contact']}")
                st.write(f"**Available Days:** {row['available_days']}")
                if st.session_state["is_admin"]:
                    new_name = st.text_input("Name", row['name'], key=f"name_{row['doctor_id']}")
                    new_spec = st.text_input("Specialization", row['specialization'], key=f"spec_{row['doctor_id']}")
                    new_contact = st.text_input("Contact", row['contact'], key=f"contact_{row['doctor_id']}")
                    new_days = st.text_input("Available Days", row['available_days'], key=f"days_{row['doctor_id']}")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("Update", key=f"upd_{row['doctor_id']}"):
                            update_doctor(row['doctor_id'], new_name, new_spec, new_contact, new_days)
                            st.success("Updated successfully!")
                            st.rerun()
                    with col2:
                        if st.button("Delete", key=f"del_{row['doctor_id']}"):
                            delete_doctor(row['doctor_id'])
                            st.warning("Deleted successfully!")
                            st.rerun()
                else:
                    st.info("Login as admin to edit or delete records.")

#Patients
elif choice == "Patients":
    st.subheader("Manage Patients")
    tab1, tab2 = st.tabs(["Add Patient", "View / Edit / Delete Patients"])

    with tab1:
        if st.session_state["is_admin"]:
            with st.form("patient_form"):
                name = st.text_input("Full Name")
                age = st.number_input("Age", 1, 120)
                gender = st.selectbox("Gender", ["Male", "Female", "Other"])
                contact = st.text_input("Contact Number")
                address = st.text_area("Address")
                history = st.text_area("Medical History")
                submit = st.form_submit_button("Add Patient")
                if submit:
                    if name:
                        add_patient(name, age, gender, contact, address, history)
                        st.success(f"Patient {name} added successfully!")
                    else:
                        st.error("Name cannot be empty!")
        else:
            st.warning("Admin access required to add patients.")

    with tab2:
        patients = get_patients()
        for _, row in patients.iterrows():
            with st.expander(f"👤 {row['name']} (Age {row['age']})"):
                st.write(f"**Gender:** {row['gender']}")
                st.write(f"**Contact:** {row['contact']}")
                st.write(f"**Address:** {row['address']}")
                st.write(f"**Medical History:** {row['medical_history']}")
                if st.session_state["is_admin"]:
                    new_name = st.text_input("Name", row['name'], key=f"pname_{row['patient_id']}")
                    new_age = st.number_input("Age", 1, 120, row['age'], key=f"page_{row['patient_id']}")
                    new_gender = st.selectbox("Gender", ["Male", "Female", "Other"],
                                              index=["Male", "Female", "Other"].index(row['gender']),
                                              key=f"pgender_{row['patient_id']}")
                    new_contact = st.text_input("Contact", row['contact'], key=f"pcontact_{row['patient_id']}")
                    new_address = st.text_area("Address", row['address'], key=f"paddr_{row['patient_id']}")
                    new_history = st.text_area("Medical History", row['medical_history'], key=f"phist_{row['patient_id']}")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("Update", key=f"pupd_{row['patient_id']}"):
                            update_patient(row['patient_id'], new_name, new_age, new_gender, new_contact, new_address, new_history)
                            st.success("Updated successfully!")
                            st.rerun()
                    with col2:
                        if st.button("Delete", key=f"pdel_{row['patient_id']}"):
                            delete_patient(row['patient_id'])
                            st.warning("Deleted successfully!")
                            st.rerun()
                else:
                    st.info("Login as admin to edit or delete records.")

#Appointments
elif choice == "Appointments":
    st.subheader("Manage Appointments")
    tab1, tab2 = st.tabs(["Add Appointment", "View Appointments"])

    with tab1:
        patients = get_patients()
        doctors = get_doctors()

        if not patients.empty and not doctors.empty:
            with st.form("appointment_form"):
                patient_id = st.selectbox("Select Patient", patients['patient_id'])
                doctor_id = st.selectbox("Select Doctor", doctors['doctor_id'])
                date = st.date_input("Appointment Date")
                time = st.time_input("Appointment Time")
                submit = st.form_submit_button("Schedule Appointment")
                if submit:
                    success, message = add_appointment(patient_id, doctor_id, date, time)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)
        else:
            st.warning("Add at least one patient and one doctor first.")

    with tab2:
        st.dataframe(get_appointments())

#Billing
elif choice == "Billing":
    st.subheader("Manage Billing")
    tab1, tab2 = st.tabs(["Add Bill", "View Bills"])

    with tab1:
        appointments = get_appointments()
        if not appointments.empty:
            with st.form("bill_form"):
                appointment_id = st.selectbox("Select Appointment ID", appointments['appointment_id'])
                total_amount = st.number_input("Total Amount", min_value=0.0, step=0.5)
                payment_status = st.selectbox("Payment Status", ["Paid", "Pending"])
                payment_date = st.date_input("Payment Date")
                submit = st.form_submit_button("Generate Bill")
                if submit:
                    add_bill(appointment_id, total_amount, payment_status, payment_date)
                    st.success("Bill generated successfully!")
        else:
            st.warning("No appointments found to generate bills for.")

    with tab2:
        st.dataframe(get_bills())
