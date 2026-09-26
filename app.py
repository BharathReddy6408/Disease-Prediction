"""
================================================================================
AI CLINICAL DECISION SUPPORT & DRUG RECOMMENDATION WEB APPLICATION
================================================================================
Flask Web Application providing:
- Clinical Landing Page (Home)
- Secure User Authentication (Sign In & Sign Up)
- Interactive Clinical Dashboard:
  * Patient Demographics Intake
  * Searchable Tag-Based Symptom Selector (132 Symptoms + 1-Click Presets)
  * 5 Machine Learning Models Inference & Consensus Voting
  * Medicines to Take (Pharmacotherapy & Drug Guidance)
  * What to Do for Disease to Go (Precautions & Lifestyle Steps)
  * Printable Diagnostic Slips & Historical Patient Records
================================================================================
"""

import os
import sys
import json
from functools import wraps
from datetime import datetime

from flask import (
    Flask, render_template, request, redirect, url_for,
    flash, session, jsonify, abort
)

# Project dependencies
from database import (
    init_db, create_user, authenticate_user, get_user_by_id,
    save_diagnosis, get_user_diagnoses, get_diagnosis_by_id,
    get_total_diagnoses_count
)
from DD import MedicalMLBackend
from disease_data import DISEASE_INFO, PRESET_CASES

# Initialize Flask application
app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "clinical-ai-secret-key-2026-prod")

# Initialize Database and Machine Learning Backend
init_db()
ml_backend = MedicalMLBackend(base_dir=os.path.dirname(os.path.abspath(__file__)))


# ------------------------------------------------------------------------------
# AUTHENTICATION DECORATOR & CONTEXT PROCESSORS
# ------------------------------------------------------------------------------

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            flash("Please sign in to access the clinical diagnostic dashboard.", "warning")
            return redirect(url_for("login", next=request.url))
        return f(*args, **kwargs)
    return decorated_function


@app.context_processor
def inject_global_data():
    """Provides current user details and app stats across all templates."""
    user = None
    if "user_id" in session:
        user = get_user_by_id(session["user_id"])
    return {
        "current_user": user,
        "current_year": datetime.now().year,
        "total_diseases_count": len(DISEASE_INFO),
        "total_symptoms_count": len(ml_backend.symptoms_raw),
        "total_models_count": len(ml_backend.models)
    }


# ------------------------------------------------------------------------------
# CORE WEB ROUTES
# ------------------------------------------------------------------------------

@app.route("/")
def home():
    """Renders the public clinical landing page."""
    total_diagnoses = get_total_diagnoses_count()
    return render_template(
        "home.html",
        model_accuracies=ml_backend.model_accuracies,
        total_diagnoses=total_diagnoses
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    """Handles doctor / user sign-in."""
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        user = authenticate_user(email, password)
        if user:
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_role"] = user["role"]
            flash(f"Welcome back, {user['name']}!", "success")

            next_page = request.args.get("next")
            return redirect(next_page or url_for("dashboard"))
        else:
            flash("Invalid email or password. Please verify your credentials.", "danger")

    return render_template("login.html")


@app.route("/demo-login")
def demo_login():
    """Provides instant 1-click access using the seeded doctor credentials."""
    user = authenticate_user("doctor@hospital.com", "doctor123")
    if user:
        session["user_id"] = user["id"]
        session["user_name"] = user["name"]
        session["user_role"] = user["role"]
        flash("Successfully logged in with Demo Doctor Account!", "success")
        return redirect(url_for("dashboard"))
    flash("Demo account could not be accessed.", "danger")
    return redirect(url_for("login"))


@app.route("/signup", methods=["GET", "POST"])
def signup():
    """Handles new physician / patient account registration."""
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        role = request.form.get("role", "Doctor").strip()

        if not name or not email or not password:
            flash("Please fill in all required fields.", "warning")
            return render_template("signup.html")

        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "warning")
            return render_template("signup.html")

        user_id = create_user(name, email, password, role)
        if user_id:
            session["user_id"] = user_id
            session["user_name"] = name
            session["user_role"] = role
            flash("Account registered successfully! Welcome to Clinical AI.", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("An account with this email address already exists.", "danger")

    return render_template("signup.html")


@app.route("/logout")
def logout():
    """Clears user session and logs out."""
    session.clear()
    flash("You have been signed out safely.", "info")
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required
def dashboard():
    """Renders the comprehensive clinical diagnostic workspace."""
    user_id = session["user_id"]
    past_diagnoses = get_user_diagnoses(user_id, limit=10)
    total_user_diagnoses = len(past_diagnoses)

    # Format symptoms for frontend autocomplete selector
    symptom_list = [
        {"column": col, "display": ml_backend.symptom_col_to_display.get(col, col)}
        for col in sorted(ml_backend.symptoms_raw)
    ]

    return render_template(
        "dashboard.html",
        symptoms=symptom_list,
        presets=PRESET_CASES,
        model_accuracies=ml_backend.model_accuracies,
        model_details=ml_backend.model_details,
        recent_diagnoses=past_diagnoses,
        total_user_diagnoses=total_user_diagnoses
    )


# ------------------------------------------------------------------------------
# JSON API & DIAGNOSTIC INFERENCE ENDPOINTS
# ------------------------------------------------------------------------------

@app.route("/api/symptoms", methods=["GET"])
def api_symptoms():
    """Returns all 132 formatted symptom options."""
    symptoms = [
        {"column": col, "display": ml_backend.symptom_col_to_display.get(col, col)}
        for col in sorted(ml_backend.symptoms_raw)
    ]
    return jsonify(symptoms)


@app.route("/api/presets", methods=["GET"])
def api_presets():
    """Returns demonstration test cases."""
    return jsonify(PRESET_CASES)


@app.route("/api/predict", methods=["POST"])
@login_required
def api_predict():
    """
    Receives patient profile and list of symptoms, executes inference
    across all 5 ML models, retrieves pharmacotherapy and precautions,
    persists record, and returns full clinical JSON response.
    """
    data = request.get_json() or {}
    symptoms = data.get("symptoms", [])

    if not symptoms or not isinstance(symptoms, list):
        return jsonify({"status": "error", "message": "Please select at least 1 symptom."}), 400

    # Clean and filter symptoms
    valid_symptoms = [s for s in symptoms if s in ml_backend.symptoms_raw]
    if not valid_symptoms:
        return jsonify({"status": "error", "message": "No recognized clinical symptoms provided."}), 400

    try:
        # Run ML inference
        prediction_res = ml_backend.predict(valid_symptoms)
    except Exception as e:
        return jsonify({"status": "error", "message": f"Inference failure: {str(e)}"}), 500

    disease_key = prediction_res["consensus_disease"]
    info = DISEASE_INFO.get(disease_key, {
        "display_name": disease_key,
        "description": "Condition identified by pattern analysis across multi-model clinical features.",
        "medications": ["Consult physician for pharmacological assessment."],
        "precautions": ["Follow standard precautions.", "Seek clinical evaluation."],
        "urgency": "Moderate"
    })

    # Prepare complete diagnostic bundle
    diagnosis_data = {
        "consensus_disease": info.get("display_name", disease_key),
        "disease_key": disease_key,
        "confidence_pct": round(prediction_res["confidence_pct"], 1),
        "votes_count": prediction_res["votes_count"],
        "total_models": prediction_res["total_models"],
        "urgency": info.get("urgency", "Moderate"),
        "description": info.get("description", ""),
        "medications": info.get("medications", []),
        "precautions": info.get("precautions", []),
        "individual_predictions": {
            m_name: DISEASE_INFO.get(pred, {}).get("display_name", pred)
            for m_name, pred in prediction_res["individual_predictions"].items()
        }
    }

    patient_data = {
        "name": data.get("name", "Anonymous Patient").strip() or "Anonymous Patient",
        "age": int(data.get("age", 30)) if str(data.get("age", "")).isdigit() else 30,
        "gender": data.get("gender", "Male"),
        "blood_group": data.get("blood_group", "O+"),
        "medical_notes": data.get("medical_notes", "").strip(),
        "symptoms": [ml_backend.symptom_col_to_display.get(s, s) for s in valid_symptoms]
    }

    # Save to SQLite database
    user_id = session.get("user_id")
    diagnosis_id = save_diagnosis(user_id, patient_data, diagnosis_data)

    return jsonify({
        "status": "success",
        "diagnosis_id": diagnosis_id,
        "patient": patient_data,
        "diagnosis": diagnosis_data,
        "model_accuracies": {k: f"{v*100:.1f}%" for k, v in ml_backend.model_accuracies.items()},
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


@app.route("/report/<int:diagnosis_id>")
@login_required
def view_report(diagnosis_id):
    """Renders a printable, official hospital diagnostic slip."""
    record = get_diagnosis_by_id(diagnosis_id)
    if not record:
        flash("Diagnosis record not found.", "danger")
        return redirect(url_for("dashboard"))

    # Verify authorization
    if record["user_id"] != session.get("user_id"):
        flash("Unauthorized access to patient record.", "danger")
        return redirect(url_for("dashboard"))

    doctor = get_user_by_id(record["user_id"])
    return render_template(
        "report_print.html",
        record=record,
        doctor=doctor
    )


# ------------------------------------------------------------------------------
# MAIN EXECUTION ENTRYPOINT
# ------------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 70)
    print("AI Clinical Decision Support & Drug Recommendation System")
    print("Starting Web Server at: http://127.0.0.1:5000")
    print("Seeded Demo Doctor Login: doctor@hospital.com | Password: doctor123")
    print("=" * 70)
    app.run(host="127.0.0.1", port=5000, debug=True)
