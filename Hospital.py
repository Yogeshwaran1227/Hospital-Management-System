import streamlit as st
import mysql.connector
import pandas as pd

#CONNECT SQL
def get_connection():
    return mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"]
    )

#DOCTOR
def add_doctor(name, specialization, contact, available_days):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO doctors (name, specialization, contact, available_days) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, specialization, contact, available_days))
    conn.commit()
    conn.close()

def get_doctors():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM doctors", conn)
    conn.close()
    return df

#PATIENT
def add_patient(name, age, gender, contact, address, history):
    conn = get_connection()
    cursor = conn.cursor()
    query = """INSERT INTO patients (name, age, gender, contact, address, medical_history)
               VALUES (%s, %s, %s, %s, %s, %s)"""
    cursor.execute(query, (name, age, gender, contact, address, history))
    conn.commit()
    conn.close()

def get_patients():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM patients", conn)
    conn.close()
    return df

#APPOINTMENT
def is_doctor_available(doctor_id, date, time):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT COUNT(*) FROM appointments
           WHERE doctor_id = %s AND appointment_date = %s AND appointment_time = %s""",
        (doctor_id, date, time),
    )
    count = cursor.fetchone()[0]
    conn.close()
    return count == 0


def add_appointment(patient_id, doctor_id, date, time):
    if not is_doctor_available(doctor_id, date, time):
        return False, "This doctor already has an appointment at that date and time."

    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (patient_id, doctor_id, date, time))
    conn.commit()
    conn.close()
    return True, "Appointment scheduled successfully!"

def get_appointments():
    conn = get_connection()
    df = pd.read_sql("""
        SELECT a.appointment_id, p.name AS patient, d.name AS doctor,
               a.appointment_date, a.appointment_time, a.status
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
        ORDER BY a.appointment_date
    """, conn)
    conn.close()
    return df

#BILLING
def add_bill(appointment_id, total_amount, status, payment_date):
    conn = get_connection()
    cursor = conn.cursor()
    query = """INSERT INTO billing (appointment_id, total_amount, payment_status, payment_date)
               VALUES (%s, %s, %s, %s)"""
    cursor.execute(query, (appointment_id, total_amount, status, payment_date))
    conn.commit()
    conn.close()

def get_bills():
    conn = get_connection()
    df = pd.read_sql("""
        SELECT b.bill_id, p.name AS patient, d.name AS doctor,
               b.total_amount, b.payment_status, b.payment_date
        FROM billing b
        JOIN appointments a ON b.appointment_id = a.appointment_id
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
    """, conn)
    conn.close()
    return df

#UPDATE / DELETE DOCTORS
def update_doctor(doctor_id, name, specialization, contact, available_days):
    conn = get_connection()
    cursor = conn.cursor()
    query = """UPDATE doctors SET name=%s, specialization=%s, contact=%s, available_days=%s WHERE doctor_id=%s"""
    cursor.execute(query, (name, specialization, contact, available_days, doctor_id))
    conn.commit()
    conn.close()

def delete_doctor(doctor_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM doctors WHERE doctor_id=%s", (doctor_id,))
    conn.commit()
    conn.close()

#UPDATE / DELETE PATIENTS
def update_patient(patient_id, name, age, gender, contact, address, history):
    conn = get_connection()
    cursor = conn.cursor()
    query = """UPDATE patients SET name=%s, age=%s, gender=%s, contact=%s, address=%s, medical_history=%s WHERE patient_id=%s"""
    cursor.execute(query, (name, age, gender, contact, address, history, patient_id))
    conn.commit()
    conn.close()

def delete_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE patient_id=%s", (patient_id,))
    conn.commit()
    conn.close()

