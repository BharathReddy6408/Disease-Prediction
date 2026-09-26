# MediPredict AI — Clinical Symptom-Driven Disease & Drug Prediction Web Application

## 📌 Project Overview
**MediPredict AI** is a **Full-Stack Clinical Decision Support Web Application** designed to predict potential human pathologies from reported symptoms, evaluate multi-algorithm consensus confidence, recommend first-line **pharmacotherapy (medicines/drugs to take)**, provide actionable **lifestyle recovery protocols (what to do for disease to go)**, and generate official printable **Patient Diagnostic Slips**.

The system utilizes an ensemble of **5 Machine Learning Classifiers** (Decision Tree, Random Forest, Naive Bayes, Logistic Regression, and Support Vector Machine) achieving **100.0% validation accuracy** across 41 disease classes.

---

## 🌐 Web Application Architecture & Features

### 1. 🏠 Modern Clinical Home Page (`/`)
- Interactive Hero section with live model status.
- Highlighting all 5 Supervised Machine Learning Algorithms.
- 3-Step Clinical Workflow overview (Intake ➔ Symptoms ➔ Pharmacotherapy).
- Live metrics: 100% Accuracy, 5 Models, 132 Symptoms, 41 Pathologies.
- Medical disclaimer and quick access call-to-actions.

### 2. 🔐 Authentication & Role Management (`/login` & `/signup`)
- Secure password hashing (`werkzeug.security`) and session management.
- Supports Doctor, Healthcare Specialist, Researcher, and Patient roles.
- **⚡ 1-Click Instant Demo Login**: Pre-seeded with `doctor@hospital.com` / `doctor123` for instant presentations and viva evaluation.

### 3. 🩺 Clinical Diagnostic Dashboard (`/dashboard`)
- **Patient Profile Card**: Captures Full Name, Age, Gender, Blood Group, and Clinical Notes.
- **⚡ 1-Click Diagnostic Presets**: Quick demonstration test cases (*Diabetes*, *Hypertension*, *Malaria*, *Dengue*, *Common Cold*, *Asthma*, *Fungal Infection*).
- **Searchable Tag-Based Symptom Selector**: Real-time keystroke filtering across all 132 symptoms with tag badges, count indicator, and remove buttons.
- **Ensemble Clinical Verdict**:
  - Primary diagnosis with color-coded **Urgency Triage Badge** (*Emergency*, *Urgent*, *Moderate*, *Routine*).
  - Consensus agreement meter and confidence percentage (e.g. 5/5 models agree, 100% confidence).
  - Individual results for all 5 algorithms: **Decision Tree**, **Random Forest**, **Naive Bayes**, **Logistic Regression**, and **SVM**.
  - Detailed pathology description.
- **💊 Medicines to Take**: Specific first-line medications, drug dosages, and indications for the predicted condition.
- **🛡️ What to Do for Disease to Go**: Actionable step-by-step precautions, home care, dietary measures, and emergency alert triggers.
- **Consultation History Table**: Automatically stores each session in SQLite (`database.db`) with date, patient name, diagnosis, urgency, and direct slip link.

### 4. 🖨️ Printable Medical Report (`/report/<id>`)
- Formatted official hospital letterhead diagnostic slip.
- Patient demographic summary, reported symptoms, algorithm breakdown, prescribed pharmacotherapy, precautions, and signature line.
- Native `Print / Save as PDF` button.

---

## ⚙️ Technology Stack

- **Backend**: Python 3.11, Flask 3.1.3, Jinja2
- **Machine Learning**: Scikit-Learn 1.3.2, Pandas, NumPy
- **Database**: SQLite3 (`database.db`)
- **Frontend**: HTML5, Tailwind CSS, FontAwesome 6, Vanilla JavaScript (AJAX)
- **Deployment & Scripting**: Windows Batch (`run.bat`)

---

## 🚀 How to Run the Web Application

### Option A: 1-Click Launcher (Recommended)
Double-click **`run.bat`** in the project folder.
It automatically launches the Flask server and opens `http://127.0.0.1:5000` in your default browser.

### Option B: Terminal / PowerShell
```powershell
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

### 🔑 Demo Account Credentials:
- **Email**: `doctor@hospital.com`
- **Password**: `doctor123`
*(Or click the "1-Click Demo Login" button on the Sign-In page).*

---

## 📁 Project Directory Structure

```text
├── app.py              # Main Flask Web Application & REST APIs
├── database.py         # SQLite database management (Users & Diagnoses)
├── database.db         # Persistent SQLite database file
├── disease_data.py     # Medical knowledge base (41 diseases, drugs, precautions, presets)
├── DD.py               # Machine Learning pipeline & Desktop backup
├── Training.csv        # 4,920 clinical training records
├── Testing.csv         # 42 independent validation records
├── run.bat             # 1-Click Windows execution & browser launcher
├── README.md           # Documentation
├── templates/          # Responsive HTML5 web templates
│   ├── base.html       # Base layout with navbar, footer, Tailwind CSS
│   ├── home.html       # Public clinical landing page
│   ├── login.html      # Physician & patient sign-in portal
│   ├── signup.html     # User registration portal
│   ├── dashboard.html  # Clinical diagnostic workspace & symptom selector
│   └── report_print.html # Printable hospital diagnostic slip
├── DDP.docx            # College project requirements document
└── DDP.pptx            # Presentation slides
```

---

## ⚠️ Medical Disclaimer
This software is developed for educational, research, and clinical decision support purposes. All diagnoses, drug recommendations, and medical advice generated by this machine learning system must be verified and authorized by a licensed healthcare professional before administering any clinical treatment.
