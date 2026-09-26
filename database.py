"""
Database Management Module for Symptom-Driven Disease & Drug Prediction Web Application.
Uses SQLite for persistent storage of users, patient profiles, and diagnosis history.
"""

import sqlite3
import os
import json
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")


def get_db_connection():
    """Returns a connection to the SQLite database with dictionary-like row access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initializes database tables and creates the default demo user account."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'Doctor',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Diagnoses Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diagnoses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            patient_name TEXT NOT NULL,
            patient_age INTEGER,
            patient_gender TEXT,
            patient_blood_group TEXT,
            medical_notes TEXT,
            symptoms_json TEXT NOT NULL,
            predicted_disease TEXT NOT NULL,
            confidence REAL NOT NULL,
            urgency TEXT NOT NULL,
            algo_results_json TEXT NOT NULL,
            medications_json TEXT NOT NULL,
            precautions_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()

    # Seed demo user if no users exist
    cursor.execute("SELECT id FROM users WHERE email = ?", ("doctor@hospital.com",))
    if not cursor.fetchone():
        demo_pwd_hash = generate_password_hash("doctor123")
        cursor.execute("""
            INSERT INTO users (name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        """, ("Dr. Sarah Mitchell", "doctor@hospital.com", demo_pwd_hash, "Senior Physician"))
        conn.commit()

    conn.close()


def create_user(name, email, password, role="Doctor"):
    """Registers a new user. Returns user_id on success or None if email already exists."""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        pwd_hash = generate_password_hash(password)
        cursor.execute("""
            INSERT INTO users (name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        """, (name.strip(), email.strip().lower(), pwd_hash, role.strip()))
        conn.commit()
        user_id = cursor.lastrowid
        return user_id
    except sqlite3.IntegrityError:
        return None
    finally:
        conn.close()


def authenticate_user(email, password):
    """Verifies user credentials. Returns user dict on success, None on failure."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email.strip().lower(),))
    user = cursor.fetchone()
    conn.close()

    if user and check_password_hash(user["password_hash"], password):
        return dict(user)
    return None


def get_user_by_id(user_id):
    """Fetches user details by user ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, role, created_at FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None


def save_diagnosis(user_id, patient_data, diagnosis_data):
    """Saves a new patient diagnostic session to the database."""
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO diagnoses (
            user_id, patient_name, patient_age, patient_gender, patient_blood_group,
            medical_notes, symptoms_json, predicted_disease, confidence, urgency,
            algo_results_json, medications_json, precautions_json
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        patient_data.get("name", "Anonymous Patient"),
        patient_data.get("age", 30),
        patient_data.get("gender", "Not Specified"),
        patient_data.get("blood_group", "N/A"),
        patient_data.get("medical_notes", ""),
        json.dumps(patient_data.get("symptoms", [])),
        diagnosis_data["consensus_disease"],
        diagnosis_data["confidence_pct"],
        diagnosis_data["urgency"],
        json.dumps(diagnosis_data["individual_predictions"]),
        json.dumps(diagnosis_data["medications"]),
        json.dumps(diagnosis_data["precautions"])
    ))

    conn.commit()
    diag_id = cursor.lastrowid
    conn.close()
    return diag_id


def get_user_diagnoses(user_id, limit=20):
    """Retrieves previous diagnoses for a specific user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM diagnoses
        WHERE user_id = ?
        ORDER BY created_at DESC
        LIMIT ?
    """, (user_id, limit))
    rows = cursor.fetchall()
    conn.close()

    results = []
    for r in rows:
        item = dict(r)
        item["symptoms"] = json.loads(item["symptoms_json"])
        item["algo_results"] = json.loads(item["algo_results_json"])
        item["medications"] = json.loads(item["medications_json"])
        item["precautions"] = json.loads(item["precautions_json"])
        results.append(item)
    return results


def get_diagnosis_by_id(diagnosis_id):
    """Retrieves a single diagnosis record by its ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM diagnoses WHERE id = ?", (diagnosis_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    item = dict(row)
    item["symptoms"] = json.loads(item["symptoms_json"])
    item["algo_results"] = json.loads(item["algo_results_json"])
    item["medications"] = json.loads(item["medications_json"])
    item["precautions"] = json.loads(item["precautions_json"])
    return item


def get_total_diagnoses_count(user_id=None):
    """Returns total count of diagnoses stored in the system."""
    conn = get_db_connection()
    cursor = conn.cursor()
    if user_id:
        cursor.execute("SELECT COUNT(*) FROM diagnoses WHERE user_id = ?", (user_id,))
    else:
        cursor.execute("SELECT COUNT(*) FROM diagnoses")
    count = cursor.fetchone()[0]
    conn.close()
    return count
