import sqlite3
import pandas as pd

DB_NAME = "patients.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT,
        dob TEXT,
        email TEXT,
        glucose REAL,
        haemoglobin REAL,
        cholesterol REAL,
        remarks TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_patient(
    name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients
    (
        full_name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    ))

    conn.commit()
    conn.close()

def get_patients():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM patients",
        conn
    )

    conn.close()

    return df
def delete_patient(patient_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (patient_id,)
    )

    conn.commit()
    conn.close()

def update_patient(
    patient_id,
    name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patients
    SET
    full_name=?,
    dob=?,
    email=?,
    glucose=?,
    haemoglobin=?,
    cholesterol=?,
    remarks=?
    WHERE id=?
    """,
    (
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks,
        patient_id
    ))

    conn.commit()
    conn.close()

def get_patient_by_id(patient_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE id=?",
        (patient_id,)
    )

    patient = cursor.fetchone()

    conn.close()

    return patient


def update_patient(
    patient_id,
    name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        UPDATE patients
        SET
            full_name=?,
            dob=?,
            email=?,
            glucose=?,
            haemoglobin=?,
            cholesterol=?,
            remarks=?
        WHERE id=?
    """,
    (
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks,
        patient_id
    ))

    conn.commit()

    conn.close()