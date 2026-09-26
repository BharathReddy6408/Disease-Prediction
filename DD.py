"""
================================================================================
A MACHINE LEARNING-BASED SYSTEM FOR SYMPTOM-DRIVEN DISEASE & DRUG PREDICTION
================================================================================
An enhanced, clinical decision support system integrating:
- 5 Machine Learning Algorithms (Decision Tree, Random Forest, Naive Bayes,
  Logistic Regression, Support Vector Machine)
- Multi-Model Consensus & Confidence Scoring
- Comprehensive Pharmacotherapy / Drug Recommendations
- Actionable Clinical Precautions & Lifestyle Guidance
- Searchable Symptom Selection & Preset Quick-Tests
- Exportable Clinical Diagnostic Reports (.txt)
================================================================================
"""

import os
import sys
import time
import datetime
from collections import Counter

import numpy as np
import pandas as pd

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from sklearn import preprocessing
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Import clinical knowledge base and demonstration presets
try:
    from disease_data import DISEASE_INFO, PRESET_CASES
except ImportError:
    # Fallback if imported from another directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.append(script_dir)
    from disease_data import DISEASE_INFO, PRESET_CASES


# ==============================================================================
# DATA LOADING & MACHINE LEARNING PIPELINE
# ==============================================================================

class MedicalMLBackend:
    """Manages dataset loading, model training, evaluation, and predictions."""
    
    def __init__(self, base_dir=None):
        if base_dir is None:
            self.base_dir = os.path.dirname(os.path.abspath(__file__))
        else:
            self.base_dir = base_dir

        self.train_path = os.path.join(self.base_dir, "Training.csv")
        self.test_path = os.path.join(self.base_dir, "Testing.csv")

        self.label_encoder = preprocessing.LabelEncoder()
        self.symptoms_raw = []
        self.symptom_display_to_col = {}
        self.symptom_col_to_display = {}
        self.diseases = []
        self.models = {}
        self.model_accuracies = {}
        self.model_details = {
            "Decision Tree": {
                "type": "Tree-based",
                "desc": "High interpretability, transparent hierarchical decision rules."
            },
            "Random Forest": {
                "type": "Ensemble (Bagging)",
                "desc": "Robust against overfitting; aggregates multi-tree votes for high stability."
            },
            "Naive Bayes": {
                "type": "Probabilistic (Gaussian)",
                "desc": "Bayesian probability theory; fast inference and handles clinical independence well."
            },
            "Logistic Regression": {
                "type": "Generalized Linear",
                "desc": "Well-calibrated multi-class classification with regularized loss."
            },
            "Support Vector Machine": {
                "type": "Max-Margin Kernel (RBF)",
                "desc": "Finds optimal separating hyperplanes in high-dimensional symptom space."
            }
        }

        self._load_and_train()

    def _format_display_name(self, raw_name):
        clean = raw_name.replace("_", " ").strip()
        clean = " ".join(clean.split())
        return clean.title()

    def _load_and_train(self):
        """Loads CSV files, trains all 5 classifiers, and computes test accuracy."""
        if not os.path.exists(self.train_path):
            raise FileNotFoundError(f"Training dataset not found at: {self.train_path}")
        if not os.path.exists(self.test_path):
            raise FileNotFoundError(f"Testing dataset not found at: {self.test_path}")

        df_train = pd.read_csv(self.train_path)
        df_test = pd.read_csv(self.test_path)

        # Drop any unexpected unnamed columns if present
        df_train = df_train.loc[:, ~df_train.columns.str.contains('^Unnamed')]
        df_test = df_test.loc[:, ~df_test.columns.str.contains('^Unnamed')]

        # Encode target labels
        df_train["prognosis"] = self.label_encoder.fit_transform(df_train["prognosis"])
        df_test["prognosis"] = self.label_encoder.transform(df_test["prognosis"])

        self.diseases = list(self.label_encoder.classes_)

        # Prepare feature matrices
        self.X_train = df_train.drop(columns=["prognosis"])
        self.y_train = df_train["prognosis"]
        self.X_test = df_test.drop(columns=["prognosis"])
        self.y_test = df_test["prognosis"]

        self.symptoms_raw = list(self.X_train.columns)

        # Build bidirectional symptom mappings
        for col in self.symptoms_raw:
            disp = self._format_display_name(col)
            self.symptom_display_to_col[disp] = col
            self.symptom_col_to_display[col] = disp

        # Initialize classifiers
        self.models = {
            "Decision Tree": DecisionTreeClassifier(random_state=42),
            "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
            "Naive Bayes": GaussianNB(),
            "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
            "Support Vector Machine": SVC(probability=True, random_state=42)
        }

        # Train models and evaluate test accuracy
        for name, model in self.models.items():
            model.fit(self.X_train, self.y_train)
            preds = model.predict(self.X_test)
            acc = accuracy_score(self.y_test, preds)
            self.model_accuracies[name] = acc

    def get_feature_vector(self, selected_symptom_cols):
        """Creates a clean DataFrame row vector for the selected symptoms."""
        vector = {col: 0 for col in self.symptoms_raw}
        for col in selected_symptom_cols:
            if col in vector:
                vector[col] = 1
        return pd.DataFrame([vector], columns=self.symptoms_raw)

    def predict(self, selected_symptom_cols):
        """Runs predictions across all 5 models and calculates consensus."""
        if not selected_symptom_cols:
            raise ValueError("No symptoms provided for diagnosis.")

        input_df = self.get_feature_vector(selected_symptom_cols)
        results = {}
        predicted_classes = []

        for name, model in self.models.items():
            pred_idx = model.predict(input_df)[0]
            disease_name = self.diseases[pred_idx]
            results[name] = disease_name
            predicted_classes.append(disease_name)

        # Calculate consensus diagnosis (majority voting)
        votes = Counter(predicted_classes)
        consensus_disease, count = votes.most_common(1)[0]
        confidence_pct = (count / len(self.models)) * 100.0

        return {
            "consensus_disease": consensus_disease,
            "confidence_pct": confidence_pct,
            "votes_count": count,
            "total_models": len(self.models),
            "individual_predictions": results
        }


# ==============================================================================
# MODERN GRAPHICAL USER INTERFACE (TKINTER + TTK)
# ==============================================================================

class ModernMedicalApp:
    """Modern clinical desktop interface for symptom-driven disease & drug prediction."""

    def __init__(self, root, backend):
        self.root = root
        self.backend = backend

        self.root.title("A Machine Learning-Based System for Symptom-Driven Disease & Drug Prediction")
        self.root.geometry("1180x800")
        self.root.minsize(1020, 720)

        # Center on screen
        self._center_window()

        # Selected symptoms storage (stores raw column names)
        self.selected_symptoms = []
        self.last_diagnostic_result = None

        # Apply Modern Color Palette
        self.colors = {
            "bg_dark": "#0f172a",       # Slate 900
            "panel_bg": "#1e293b",      # Slate 800
            "card_bg": "#1e293b",       # Slate 800
            "card_inner": "#0f172a",    # Dark inner
            "text_light": "#f8fafc",    # Slate 50
            "text_muted": "#94a3b8",    # Slate 400
            "text_dark": "#0f172a",
            "accent_teal": "#0d9488",   # Teal 600
            "accent_blue": "#0284c7",   # Sky 600
            "accent_hover": "#0f766e",  # Teal 700
            "danger": "#ef4444",        # Red 500
            "warning": "#f59e0b",       # Amber 500
            "success": "#10b981",       # Emerald 500
            "border": "#334155"         # Slate 700
        }

        self.root.configure(bg=self.colors["bg_dark"])
        self._setup_styles()
        self._build_ui()

    def _center_window(self):
        self.root.update_idletasks()
        w = 1180
        h = 800
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = max(0, (sw - w) // 2)
        y = max(0, (sh - h) // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def _setup_styles(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        # Global Notebook Tabs styling
        style.configure("TNotebook", background=self.colors["bg_dark"], borderwidth=0)
        style.configure("TNotebook.Tab",
                        background=self.colors["panel_bg"],
                        foreground=self.colors["text_muted"],
                        font=("Segoe UI", 11, "bold"),
                        padding=[18, 10],
                        borderwidth=0)
        style.map("TNotebook.Tab",
                  background=[("selected", self.colors["accent_teal"])],
                  foreground=[("selected", "#ffffff")])

        # Combobox styling
        style.configure("TCombobox",
                        fieldbackground="#1e293b",
                        background="#334155",
                        foreground="#ffffff",
                        darkcolor="#334155",
                        lightcolor="#334155",
                        arrowcolor="#ffffff",
                        padding=5)

    def _build_ui(self):
        # 1. Header Banner
        header = tk.Frame(self.root, bg="#0b1329", height=85)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        header_content = tk.Frame(header, bg="#0b1329")
        header_content.pack(fill=tk.BOTH, expand=True, padx=25, pady=10)

        title_lbl = tk.Label(header_content,
                             text="AI Clinical Decision Support & Drug Recommendation System",
                             font=("Segoe UI", 17, "bold"),
                             fg="#38bdf8",
                             bg="#0b1329")
        title_lbl.pack(anchor=tk.W)

        subtitle_lbl = tk.Label(header_content,
                                text="Multi-Model Machine Learning Engine | 5 Classifiers | 132 Clinical Features | Pharmacotherapy Guidance",
                                font=("Segoe UI", 10),
                                fg=self.colors["text_muted"],
                                bg="#0b1329")
        subtitle_lbl.pack(anchor=tk.W, pady=(2, 0))

        # Main Workspace Container (Left: Inputs, Right: Tabs)
        main_container = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)

        # ----------------------------------------------------------------------
        # LEFT PANEL: PATIENT INFO & SYMPTOM SELECTION
        # ----------------------------------------------------------------------
        left_panel = tk.Frame(main_container, bg=self.colors["panel_bg"], width=390, padx=16, pady=16)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_panel.pack_propagate(False)

        # Section 1: Patient Information
        p_hdr = tk.Label(left_panel, text="1. Patient Profile", font=("Segoe UI", 12, "bold"),
                         fg=self.colors["text_light"], bg=self.colors["panel_bg"])
        p_hdr.pack(anchor=tk.W, pady=(0, 8))

        p_card = tk.Frame(left_panel, bg=self.colors["card_inner"], padx=12, pady=10,
                          highlightbackground=self.colors["border"], highlightthickness=1)
        p_card.pack(fill=tk.X, pady=(0, 14))

        # Name
        tk.Label(p_card, text="Patient Full Name:", font=("Segoe UI", 9, "bold"),
                 fg=self.colors["text_muted"], bg=self.colors["card_inner"]).grid(row=0, column=0, sticky=tk.W, pady=3)
        self.entry_name = tk.Entry(p_card, font=("Segoe UI", 10), bg="#1e293b", fg="#ffffff",
                                   insertbackground="#ffffff", relief=tk.FLAT, highlightthickness=1,
                                   highlightbackground=self.colors["border"])
        self.entry_name.grid(row=0, column=1, sticky=tk.EW, padx=(8, 0), pady=3)
        self.entry_name.insert(0, "John Doe")

        # Age & Gender
        tk.Label(p_card, text="Age / Gender:", font=("Segoe UI", 9, "bold"),
                 fg=self.colors["text_muted"], bg=self.colors["card_inner"]).grid(row=1, column=0, sticky=tk.W, pady=3)
        age_gender_frame = tk.Frame(p_card, bg=self.colors["card_inner"])
        age_gender_frame.grid(row=1, column=1, sticky=tk.EW, padx=(8, 0), pady=3)

        self.spin_age = tk.Spinbox(age_gender_frame, from_=1, to=120, width=5, font=("Segoe UI", 10),
                                   bg="#1e293b", fg="#ffffff", relief=tk.FLAT, highlightthickness=1,
                                   highlightbackground=self.colors["border"])
        self.spin_age.delete(0, tk.END)
        self.spin_age.insert(0, "35")
        self.spin_age.pack(side=tk.LEFT, padx=(0, 6))

        self.combo_gender = ttk.Combobox(age_gender_frame, values=["Male", "Female", "Other"],
                                         width=8, state="readonly", font=("Segoe UI", 9))
        self.combo_gender.set("Male")
        self.combo_gender.pack(side=tk.LEFT, fill=tk.X, expand=True)

        p_card.columnconfigure(1, weight=1)

        # Section 2: Symptom Selector
        s_hdr = tk.Label(left_panel, text="2. Symptom Selection", font=("Segoe UI", 12, "bold"),
                         fg=self.colors["text_light"], bg=self.colors["panel_bg"])
        s_hdr.pack(anchor=tk.W, pady=(0, 6))

        # Search Bar
        search_frame = tk.Frame(left_panel, bg=self.colors["panel_bg"])
        search_frame.pack(fill=tk.X, pady=(0, 6))

        tk.Label(search_frame, text="🔍 Search:", font=("Segoe UI", 9, "bold"),
                 fg=self.colors["text_muted"], bg=self.colors["panel_bg"]).pack(side=tk.LEFT, padx=(0, 4))

        self.search_var = tk.StringVar()
        self.search_var.trace("w", self._on_search_filter)
        self.search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=("Segoe UI", 10),
                                     bg="#0f172a", fg="#ffffff", insertbackground="#ffffff",
                                     relief=tk.FLAT, highlightthickness=1,
                                     highlightbackground=self.colors["border"])
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.search_entry.bind("<Return>", lambda e: self._add_selected_from_combobox())

        # Filtered Combobox
        self.all_display_symptoms = sorted(list(self.backend.symptom_display_to_col.keys()))
        self.combo_symptoms = ttk.Combobox(left_panel, values=self.all_display_symptoms,
                                           font=("Segoe UI", 10), state="readonly")
        if self.all_display_symptoms:
            self.combo_symptoms.set(self.all_display_symptoms[0])
        self.combo_symptoms.pack(fill=tk.X, pady=(0, 6))

        # Add Button
        btn_add = tk.Button(left_panel, text="➕ Add Symptom", command=self._add_selected_from_combobox,
                            bg=self.colors["accent_blue"], fg="#ffffff", activebackground="#0369a1",
                            activeforeground="#ffffff", font=("Segoe UI", 9, "bold"),
                            relief=tk.FLAT, cursor="hand2", pady=4)
        btn_add.pack(fill=tk.X, pady=(0, 8))

        # Selected Symptoms Label & Listbox
        self.lbl_selected_count = tk.Label(left_panel, text="Selected Symptoms (0):",
                                           font=("Segoe UI", 9, "bold"),
                                           fg=self.colors["text_muted"], bg=self.colors["panel_bg"])
        self.lbl_selected_count.pack(anchor=tk.W, pady=(0, 4))

        list_container = tk.Frame(left_panel, bg=self.colors["card_inner"],
                                  highlightbackground=self.colors["border"], highlightthickness=1)
        list_container.pack(fill=tk.BOTH, expand=True, pady=(0, 8))

        scrollbar = tk.Scrollbar(list_container, orient=tk.VERTICAL)
        self.listbox_selected = tk.Listbox(list_container, selectmode=tk.SINGLE, font=("Segoe UI", 9),
                                           bg=self.colors["card_inner"], fg="#e2e8f0",
                                           selectbackground=self.colors["accent_teal"],
                                           selectforeground="#ffffff", relief=tk.FLAT,
                                           yscrollcommand=scrollbar.set, borderwidth=0)
        scrollbar.config(command=self.listbox_selected.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox_selected.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4, pady=4)

        # List Action Buttons (Remove / Clear)
        list_btns_frame = tk.Frame(left_panel, bg=self.colors["panel_bg"])
        list_btns_frame.pack(fill=tk.X, pady=(0, 10))

        btn_remove = tk.Button(list_btns_frame, text="❌ Remove Selected", command=self._remove_symptom,
                               bg="#334155", fg="#f1f5f9", activebackground="#475569",
                               font=("Segoe UI", 8), relief=tk.FLAT, cursor="hand2", padx=6, pady=3)
        btn_remove.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

        btn_clear = tk.Button(list_btns_frame, text="🧹 Clear All", command=self._clear_symptoms,
                              bg="#334155", fg="#f1f5f9", activebackground="#475569",
                              font=("Segoe UI", 8), relief=tk.FLAT, cursor="hand2", padx=6, pady=3)
        btn_clear.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(4, 0))

        # Quick Test Presets
        preset_frame = tk.Frame(left_panel, bg=self.colors["panel_bg"])
        preset_frame.pack(fill=tk.X, pady=(0, 12))

        tk.Label(preset_frame, text="⚡ Quick Test Preset:", font=("Segoe UI", 9, "bold"),
                 fg=self.colors["text_muted"], bg=self.colors["panel_bg"]).pack(side=tk.LEFT, padx=(0, 4))

        self.preset_var = tk.StringVar()
        preset_names = list(PRESET_CASES.keys())
        combo_preset = ttk.Combobox(preset_frame, textvariable=self.preset_var,
                                    values=preset_names, font=("Segoe UI", 9), state="readonly")
        combo_preset.pack(side=tk.LEFT, fill=tk.X, expand=True)
        combo_preset.bind("<<ComboboxSelected>>", self._on_preset_selected)

        # Primary Action Buttons
        self.btn_predict = tk.Button(left_panel, text="🔬 Run Clinical Diagnosis",
                                     command=self.run_diagnosis,
                                     bg=self.colors["accent_teal"], fg="#ffffff",
                                     activebackground=self.colors["accent_hover"],
                                     activeforeground="#ffffff",
                                     font=("Segoe UI", 12, "bold"),
                                     relief=tk.FLAT, cursor="hand2", pady=8)
        self.btn_predict.pack(fill=tk.X, pady=(0, 6))

        btn_reset = tk.Button(left_panel, text="🔄 Reset Form",
                              command=self.reset_entire_form,
                              bg="#1e293b", fg=self.colors["text_muted"],
                              activebackground="#334155", activeforeground="#ffffff",
                              font=("Segoe UI", 9), relief=tk.FLAT, cursor="hand2", pady=4)
        btn_reset.pack(fill=tk.X)

        # ----------------------------------------------------------------------
        # RIGHT PANEL: TABBED INTERFACE
        # ----------------------------------------------------------------------
        right_panel = tk.Frame(main_container, bg=self.colors["bg_dark"])
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.notebook = ttk.Notebook(right_panel)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        # Tab 1: Clinical Diagnosis & Drug Recommendations
        self.tab_diagnosis = tk.Frame(self.notebook, bg=self.colors["bg_dark"], padx=15, pady=15)
        self.notebook.add(self.tab_diagnosis, text="  🏥 Diagnosis & Medications  ")

        # Tab 2: Model Performance & Benchmark
        self.tab_models = tk.Frame(self.notebook, bg=self.colors["bg_dark"], padx=20, pady=20)
        self.notebook.add(self.tab_models, text="  📊 Model Accuracies  ")

        # Tab 3: Printable Patient Slip & Export
        self.tab_report = tk.Frame(self.notebook, bg=self.colors["bg_dark"], padx=15, pady=15)
        self.notebook.add(self.tab_report, text="  📄 Patient Report & Export  ")

        # Build individual tab content
        self._build_tab_diagnosis()
        self._build_tab_models()
        self._build_tab_report()

    # --------------------------------------------------------------------------
    # TAB 1: DIAGNOSIS & DRUG RECOMMENDATIONS
    # --------------------------------------------------------------------------
    def _build_tab_diagnosis(self):
        # Top banner: Primary Diagnosis Card
        self.card_consensus = tk.Frame(self.tab_diagnosis, bg=self.colors["panel_bg"],
                                       padx=18, pady=14, highlightbackground=self.colors["border"],
                                       highlightthickness=1)
        self.card_consensus.pack(fill=tk.X, pady=(0, 12))

        top_row = tk.Frame(self.card_consensus, bg=self.colors["panel_bg"])
        top_row.pack(fill=tk.X)

        tk.Label(top_row, text="PRIMARY ENSEMBLE DIAGNOSIS", font=("Segoe UI", 9, "bold"),
                 fg=self.colors["text_muted"], bg=self.colors["panel_bg"]).pack(side=tk.LEFT)

        self.lbl_urgency_badge = tk.Label(top_row, text="STATUS: AWAITING INPUT",
                                          font=("Segoe UI", 9, "bold"),
                                          fg="#ffffff", bg="#475569", padx=8, pady=2)
        self.lbl_urgency_badge.pack(side=tk.RIGHT)

        self.lbl_predicted_disease = tk.Label(self.card_consensus,
                                              text="No Diagnosis Performed Yet",
                                              font=("Segoe UI", 18, "bold"),
                                              fg="#38bdf8", bg=self.colors["panel_bg"])
        self.lbl_predicted_disease.pack(anchor=tk.W, pady=(4, 2))

        self.lbl_confidence = tk.Label(self.card_consensus,
                                       text="Select symptoms from the left panel and click 'Run Clinical Diagnosis'.",
                                       font=("Segoe UI", 10),
                                       fg=self.colors["text_light"], bg=self.colors["panel_bg"])
        self.lbl_confidence.pack(anchor=tk.W)

        # 5 Individual Algorithm Predictions Grid
        algo_container = tk.Frame(self.tab_diagnosis, bg=self.colors["bg_dark"])
        algo_container.pack(fill=tk.X, pady=(0, 12))

        self.algo_cards = {}
        for idx, (m_name, m_info) in enumerate(self.backend.model_details.items()):
            col_frame = tk.Frame(algo_container, bg=self.colors["panel_bg"],
                                 padx=8, pady=8, highlightbackground=self.colors["border"],
                                 highlightthickness=1)
            col_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if idx == 0 else 6, 0))

            tk.Label(col_frame, text=m_name, font=("Segoe UI", 9, "bold"),
                     fg="#38bdf8", bg=self.colors["panel_bg"]).pack(anchor=tk.W)

            acc_val = self.backend.model_accuracies.get(m_name, 1.0) * 100
            tk.Label(col_frame, text=f"Acc: {acc_val:.1f}%", font=("Segoe UI", 8),
                     fg=self.colors["success"], bg=self.colors["panel_bg"]).pack(anchor=tk.W)

            res_lbl = tk.Label(col_frame, text="—", font=("Segoe UI", 10, "bold"),
                               fg=self.colors["text_light"], bg=self.colors["panel_bg"],
                               wraplength=130, justify=tk.LEFT)
            res_lbl.pack(anchor=tk.W, pady=(4, 0))

            self.algo_cards[m_name] = res_lbl

        # Middle Split: Overview & Medications
        mid_split = tk.Frame(self.tab_diagnosis, bg=self.colors["bg_dark"])
        mid_split.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Left Sub-card: Disease Overview
        card_desc = tk.Frame(mid_split, bg=self.colors["panel_bg"], padx=14, pady=12,
                             highlightbackground=self.colors["border"], highlightthickness=1)
        card_desc.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))

        tk.Label(card_desc, text="📋 Clinical Pathology Overview",
                 font=("Segoe UI", 11, "bold"),
                 fg=self.colors["text_light"], bg=self.colors["panel_bg"]).pack(anchor=tk.W, pady=(0, 6))

        self.txt_description = tk.Text(card_desc, wrap=tk.WORD, font=("Segoe UI", 10),
                                       bg=self.colors["card_inner"], fg="#e2e8f0",
                                       relief=tk.FLAT, height=6, borderwidth=0, padx=8, pady=8)
        self.txt_description.pack(fill=tk.BOTH, expand=True)
        self.txt_description.insert(tk.END, "Diagnostic overview will appear here after analysis.")
        self.txt_description.config(state=tk.DISABLED)

        # Right Sub-card: Recommended Medications (Drugs)
        card_drugs = tk.Frame(mid_split, bg=self.colors["panel_bg"], padx=14, pady=12,
                              highlightbackground=self.colors["border"], highlightthickness=1)
        card_drugs.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(8, 0))

        tk.Label(card_drugs, text="💊 Recommended Pharmacotherapy (Drugs)",
                 font=("Segoe UI", 11, "bold"),
                 fg="#38bdf8", bg=self.colors["panel_bg"]).pack(anchor=tk.W, pady=(0, 6))

        self.txt_medications = tk.Text(card_drugs, wrap=tk.WORD, font=("Segoe UI", 10),
                                       bg=self.colors["card_inner"], fg="#e2e8f0",
                                       relief=tk.FLAT, height=6, borderwidth=0, padx=8, pady=8)
        self.txt_medications.pack(fill=tk.BOTH, expand=True)
        self.txt_medications.insert(tk.END, "Recommended first-line medications will appear here.")
        self.txt_medications.config(state=tk.DISABLED)

        # Bottom Card: Precautions
        card_precautions = tk.Frame(self.tab_diagnosis, bg=self.colors["panel_bg"], padx=14, pady=10,
                                    highlightbackground=self.colors["border"], highlightthickness=1)
        card_precautions.pack(fill=tk.X, pady=(0, 8))

        tk.Label(card_precautions, text="🛡️ Recommended Precautions & Lifestyle Measures",
                 font=("Segoe UI", 11, "bold"),
                 fg="#10b981", bg=self.colors["panel_bg"]).pack(anchor=tk.W, pady=(0, 4))

        self.txt_precautions = tk.Text(card_precautions, wrap=tk.WORD, font=("Segoe UI", 10),
                                       bg=self.colors["card_inner"], fg="#e2e8f0",
                                       relief=tk.FLAT, height=4, borderwidth=0, padx=8, pady=6)
        self.txt_precautions.pack(fill=tk.X)
        self.txt_precautions.insert(tk.END, "Actionable preventative measures will appear here.")
        self.txt_precautions.config(state=tk.DISABLED)

        # Clinical Disclaimer
        disclaimer = tk.Label(self.tab_diagnosis,
                              text="⚠️ Clinical Decision Support Disclaimer: This system utilizes predictive machine learning models for educational and diagnostic assistance. Prescriptions and medical plans must be verified by a licensed medical practitioner.",
                              font=("Segoe UI", 8), fg="#94a3b8", bg=self.colors["bg_dark"], wraplength=700)
        disclaimer.pack(anchor=tk.W)

    # --------------------------------------------------------------------------
    # TAB 2: MODEL ACCURACIES & BENCHMARKS
    # --------------------------------------------------------------------------
    def _build_tab_models(self):
        title = tk.Label(self.tab_models, text="Machine Learning Model Evaluation & Benchmark Summary",
                         font=("Segoe UI", 14, "bold"), fg=self.colors["text_light"], bg=self.colors["bg_dark"])
        title.pack(anchor=tk.W, pady=(0, 6))

        desc = tk.Label(self.tab_models,
                        text="The clinical database contains 4,920 Training instances and 42 Testing instances with 132 binary symptom features across 41 disease classes.\nEach algorithm is evaluated on the independent test dataset:",
                        font=("Segoe UI", 10), fg=self.colors["text_muted"], bg=self.colors["bg_dark"], justify=tk.LEFT)
        desc.pack(anchor=tk.W, pady=(0, 16))

        # Model Table
        tbl_frame = tk.Frame(self.tab_models, bg=self.colors["panel_bg"], padx=15, pady=15,
                             highlightbackground=self.colors["border"], highlightthickness=1)
        tbl_frame.pack(fill=tk.BOTH, expand=True)

        headers = ["Algorithm", "Algorithm Family", "Test Accuracy", "Clinical Characteristic"]
        col_widths = [22, 20, 15, 45]

        header_row = tk.Frame(tbl_frame, bg="#0b1329", pady=8, padx=6)
        header_row.pack(fill=tk.X)

        for h, w in zip(headers, col_widths):
            tk.Label(header_row, text=h, font=("Segoe UI", 10, "bold"),
                     fg="#38bdf8", bg="#0b1329", width=w, anchor=tk.W).pack(side=tk.LEFT, padx=5)

        for m_name, m_info in self.backend.model_details.items():
            acc = self.backend.model_accuracies.get(m_name, 1.0) * 100.0
            row = tk.Frame(tbl_frame, bg=self.colors["panel_bg"], pady=8, padx=6)
            row.pack(fill=tk.X, pady=2)

            tk.Label(row, text=m_name, font=("Segoe UI", 10, "bold"),
                     fg="#ffffff", bg=self.colors["panel_bg"], width=22, anchor=tk.W).pack(side=tk.LEFT, padx=5)
            tk.Label(row, text=m_info["type"], font=("Segoe UI", 9),
                     fg=self.colors["text_muted"], bg=self.colors["panel_bg"], width=20, anchor=tk.W).pack(side=tk.LEFT, padx=5)
            tk.Label(row, text=f"{acc:.2f}%", font=("Segoe UI", 10, "bold"),
                     fg=self.colors["success"], bg=self.colors["panel_bg"], width=15, anchor=tk.W).pack(side=tk.LEFT, padx=5)
            tk.Label(row, text=m_info["desc"], font=("Segoe UI", 9),
                     fg="#cbd5e1", bg=self.colors["panel_bg"], width=45, anchor=tk.W).pack(side=tk.LEFT, padx=5)

        # Methodology Box
        box = tk.Frame(tbl_frame, bg=self.colors["card_inner"], padx=12, pady=10,
                       highlightbackground=self.colors["border"], highlightthickness=1)
        box.pack(fill=tk.X, pady=(20, 0))

        tk.Label(box, text="💡 Ensemble Strategy (Consensus Decision):", font=("Segoe UI", 10, "bold"),
                 fg=self.colors["accent_teal"], bg=self.colors["card_inner"]).pack(anchor=tk.W)
        tk.Label(box, text="The system computes predictions across all 5 distinct ML families simultaneously. When all models agree, confidence is 100%. In rare edge cases where boundaries conflict, hard-voting consensus determines the primary clinical guidance, minimizing individual algorithm bias.",
                 font=("Segoe UI", 9), fg="#94a3b8", bg=self.colors["card_inner"], wraplength=700, justify=tk.LEFT).pack(anchor=tk.W, pady=(4, 0))

    # --------------------------------------------------------------------------
    # TAB 3: PATIENT DIAGNOSTIC REPORT & EXPORT
    # --------------------------------------------------------------------------
    def _build_tab_report(self):
        btn_bar = tk.Frame(self.tab_report, bg=self.colors["bg_dark"])
        btn_bar.pack(fill=tk.X, pady=(0, 10))

        tk.Label(btn_bar, text="Generated Patient Diagnostic Slip Preview",
                 font=("Segoe UI", 12, "bold"), fg=self.colors["text_light"],
                 bg=self.colors["bg_dark"]).pack(side=tk.LEFT)

        btn_copy = tk.Button(btn_bar, text="📋 Copy Report", command=self._copy_report_to_clipboard,
                             bg="#334155", fg="#f8fafc", activebackground="#475569",
                             font=("Segoe UI", 9), relief=tk.FLAT, cursor="hand2", padx=10, pady=4)
        btn_copy.pack(side=tk.RIGHT, padx=(6, 0))

        btn_export = tk.Button(btn_bar, text="💾 Save Report as File (.txt)", command=self._export_report_file,
                               bg=self.colors["accent_teal"], fg="#ffffff", activebackground=self.colors["accent_hover"],
                               font=("Segoe UI", 9, "bold"), relief=tk.FLAT, cursor="hand2", padx=12, pady=4)
        btn_export.pack(side=tk.RIGHT)

        report_frame = tk.Frame(self.tab_report, bg=self.colors["card_inner"],
                                highlightbackground=self.colors["border"], highlightthickness=1)
        report_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(report_frame, orient=tk.VERTICAL)
        self.txt_report_preview = tk.Text(report_frame, wrap=tk.WORD, font=("Consolas", 10),
                                          bg="#090d16", fg="#e2e8f0", relief=tk.FLAT,
                                          yscrollcommand=scrollbar.set, padx=16, pady=16)
        scrollbar.config(command=self.txt_report_preview.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.txt_report_preview.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._refresh_report_preview()

    # --------------------------------------------------------------------------
    # CONTROLLER METHODS & EVENT HANDLERS
    # --------------------------------------------------------------------------

    def _on_search_filter(self, *args):
        """Filters the combobox values based on live search keystrokes."""
        query = self.search_var.get().strip().lower()
        if not query:
            filtered = self.all_display_symptoms
        else:
            filtered = [s for s in self.all_display_symptoms if query in s.lower()]

        self.combo_symptoms["values"] = filtered
        if filtered:
            self.combo_symptoms.set(filtered[0])
        else:
            self.combo_symptoms.set("")

    def _add_selected_from_combobox(self):
        """Adds current combobox selection to the chosen symptoms list."""
        chosen_disp = self.combo_symptoms.get().strip()
        if not chosen_disp:
            return

        col_name = self.backend.symptom_display_to_col.get(chosen_disp)
        if not col_name:
            return

        if col_name in self.selected_symptoms:
            messagebox.showinfo("Duplicate", f"'{chosen_disp}' is already added to the symptom list.")
            return

        self.selected_symptoms.append(col_name)
        self.listbox_selected.insert(tk.END, f"• {chosen_disp}")
        self.lbl_selected_count.config(text=f"Selected Symptoms ({len(self.selected_symptoms)}):")

        # Clear search for convenience
        self.search_var.set("")
        self.search_entry.focus_set()

    def _remove_symptom(self):
        """Removes the selected symptom from listbox."""
        sel = self.listbox_selected.curselection()
        if not sel:
            messagebox.showinfo("Select Item", "Please select a symptom from the list to remove.")
            return

        idx = sel[0]
        del self.selected_symptoms[idx]
        self.listbox_selected.delete(idx)
        self.lbl_selected_count.config(text=f"Selected Symptoms ({len(self.selected_symptoms)}):")

    def _clear_symptoms(self):
        """Clears all selected symptoms."""
        self.selected_symptoms.clear()
        self.listbox_selected.delete(0, tk.END)
        self.lbl_selected_count.config(text="Selected Symptoms (0):")

    def _on_preset_selected(self, event=None):
        """Loads a pre-configured clinical case for instant testing/demonstration."""
        p_name = self.preset_var.get()
        preset = PRESET_CASES.get(p_name)
        if not preset:
            return

        # Set patient
        self.entry_name.delete(0, tk.END)
        self.entry_name.insert(0, preset["patient"]["name"])
        self.spin_age.delete(0, tk.END)
        self.spin_age.insert(0, preset["patient"]["age"])
        self.combo_gender.set(preset["patient"]["gender"])

        # Set symptoms
        self._clear_symptoms()
        for sym in preset["symptoms"]:
            if sym in self.backend.symptom_col_to_display:
                self.selected_symptoms.append(sym)
                disp = self.backend.symptom_col_to_display[sym]
                self.listbox_selected.insert(tk.END, f"• {disp}")

        self.lbl_selected_count.config(text=f"Selected Symptoms ({len(self.selected_symptoms)}):")

        # Automatically execute diagnosis for the preset
        self.run_diagnosis()

    def reset_entire_form(self):
        """Resets inputs, selections, and prediction displays."""
        self.entry_name.delete(0, tk.END)
        self.entry_name.insert(0, "John Doe")
        self.spin_age.delete(0, tk.END)
        self.spin_age.insert(0, "35")
        self.combo_gender.set("Male")

        self.search_var.set("")
        self.preset_var.set("")
        self._clear_symptoms()

        self.last_diagnostic_result = None

        self.lbl_predicted_disease.config(text="No Diagnosis Performed Yet", fg="#38bdf8")
        self.lbl_confidence.config(text="Select symptoms from the left panel and click 'Run Clinical Diagnosis'.")
        self.lbl_urgency_badge.config(text="STATUS: AWAITING INPUT", bg="#475569")

        for lbl in self.algo_cards.values():
            lbl.config(text="—")

        self._update_text_widget(self.txt_description, "Diagnostic overview will appear here after analysis.")
        self._update_text_widget(self.txt_medications, "Recommended first-line medications will appear here.")
        self._update_text_widget(self.txt_precautions, "Actionable preventative measures will appear here.")

        self._refresh_report_preview()

    def _update_text_widget(self, widget, content):
        widget.config(state=tk.NORMAL)
        widget.delete("1.0", tk.END)
        widget.insert(tk.END, content)
        widget.config(state=tk.DISABLED)

    def run_diagnosis(self):
        """Executes multi-model inference and updates all views."""
        if not self.selected_symptoms:
            messagebox.showwarning(
                "Symptoms Required",
                "Please select at least 1 symptom to perform diagnosis.\n(Tip: 3 or more symptoms produce more specific clinical results, or pick a Quick Test Preset)."
            )
            return

        try:
            res = self.backend.predict(self.selected_symptoms)
            self.last_diagnostic_result = res
        except Exception as e:
            messagebox.showerror("Prediction Error", f"An error occurred during inference: {str(e)}")
            return

        disease_key = res["consensus_disease"]
        conf_pct = res["confidence_pct"]
        votes = res["votes_count"]
        total_m = res["total_models"]

        # Fetch clinical knowledge
        info = DISEASE_INFO.get(disease_key, {
            "display_name": disease_key,
            "description": "Clinical condition identified by multi-classifier symptom pattern analysis.",
            "medications": ["Consult a specialist for individualized pharmacological evaluation."],
            "precautions": ["Follow standard medical precautions.", "Monitor symptom progression."],
            "urgency": "Moderate"
        })

        # Update primary banner
        self.lbl_predicted_disease.config(text=info["display_name"], fg="#ffffff")
        self.lbl_confidence.config(
            text=f"Model Consensus: {votes}/{total_m} Algorithms Agree ({conf_pct:.0f}% Confidence) | Evaluated over {len(self.selected_symptoms)} Clinical Symptoms"
        )

        urgency = info.get("urgency", "Moderate")
        urgency_colors = {
            "Emergency": self.colors["danger"],
            "Urgent": "#f97316",       # Orange
            "Moderate": self.colors["warning"],
            "Routine": self.colors["success"]
        }
        self.lbl_urgency_badge.config(
            text=f"URGENCY: {urgency.upper()}",
            bg=urgency_colors.get(urgency, "#475569")
        )

        # Update individual algorithm cards
        for m_name, pred_val in res["individual_predictions"].items():
            card_lbl = self.algo_cards.get(m_name)
            if card_lbl:
                disp_p = DISEASE_INFO.get(pred_val, {}).get("display_name", pred_val)
                card_lbl.config(text=disp_p)

        # Update description
        self._update_text_widget(self.txt_description, info["description"])

        # Update medications
        meds_text = "\n".join([f"• {m}" for m in info["medications"]])
        self._update_text_widget(self.txt_medications, meds_text)

        # Update precautions
        prec_text = "\n".join([f"{i+1}. {p}" for i, p in enumerate(info["precautions"])])
        self._update_text_widget(self.txt_precautions, prec_text)

        # Refresh report tab
        self._refresh_report_preview()

        # Switch to Diagnosis tab
        self.notebook.select(self.tab_diagnosis)

    # --------------------------------------------------------------------------
    # REPORT GENERATION & EXPORT
    # --------------------------------------------------------------------------

    def _generate_report_text(self):
        """Constructs an official patient diagnostic slip string."""
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        patient_name = self.entry_name.get().strip() or "Anonymous Patient"
        age = self.spin_age.get().strip()
        gender = self.combo_gender.get().strip()

        if not self.last_diagnostic_result:
            return (
                "========================================================================\n"
                "               CLINICAL DIAGNOSTIC DECISION REPORT                      \n"
                "========================================================================\n\n"
                "Status: No diagnostic evaluation has been executed yet.\n\n"
                "Please select clinical symptoms and execute 'Run Clinical Diagnosis'.\n"
            )

        res = self.last_diagnostic_result
        disease_key = res["consensus_disease"]
        info = DISEASE_INFO.get(disease_key, {})
        disp_name = info.get("display_name", disease_key)
        urgency = info.get("urgency", "Moderate")

        symptoms_str = "\n".join([
            f"   - {self.backend.symptom_col_to_display.get(s, s)}"
            for s in self.selected_symptoms
        ])

        algo_breakdown = "\n".join([
            f"   * {m_name:<24}: {pred}"
            for m_name, pred in res["individual_predictions"].items()
        ])

        meds_str = "\n".join([f"   [{idx+1}] {m}" for idx, m in enumerate(info.get("medications", []))])
        prec_str = "\n".join([f"   [{idx+1}] {p}" for idx, p in enumerate(info.get("precautions", []))])

        report = f"""================================================================================
                    CLINICAL DIAGNOSTIC & DRUG REPORT
================================================================================
Date & Time        : {now_str}
Facility / System  : ML-Based Clinical Decision Support System (CDSS)
================================================================================
PATIENT DEMOGRAPHICS
--------------------------------------------------------------------------------
Full Name          : {patient_name}
Age / Gender       : {age} Years / {gender}
================================================================================
REPORTED SYMPTOMS ({len(self.selected_symptoms)} Recorded)
--------------------------------------------------------------------------------
{symptoms_str}
================================================================================
DIAGNOSTIC FINDINGS & ML CONSENSUS
--------------------------------------------------------------------------------
Primary Diagnosis  : {disp_name}
Ensemble Consensus : {res['votes_count']}/{res['total_models']} Models Agree ({res['confidence_pct']:.1f}% Confidence)
Triage Urgency     : {urgency.upper()}

Multi-Algorithm Inference Breakdown:
{algo_breakdown}

Pathology Description:
{info.get('description', 'N/A')}
================================================================================
RECOMMENDED PHARMACOTHERAPY (DRUGS & MEDICATIONS)
--------------------------------------------------------------------------------
{meds_str}
================================================================================
RECOMMENDED PRECAUTIONS & LIFESTYLE MEASURES
--------------------------------------------------------------------------------
{prec_str}
================================================================================
CLINICAL DISCLAIMER & NOTICE:
This diagnostic document was synthesized using machine learning pattern analysis
for clinical decision support. Final diagnosis, prescription orders, and treatment
administration must always be verified by an authorized medical practitioner.
================================================================================
"""
        return report

    def _refresh_report_preview(self):
        text = self._generate_report_text()
        self.txt_report_preview.config(state=tk.NORMAL)
        self.txt_report_preview.delete("1.0", tk.END)
        self.txt_report_preview.insert(tk.END, text)
        self.txt_report_preview.config(state=tk.DISABLED)

    def _copy_report_to_clipboard(self):
        text = self._generate_report_text()
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("Copied", "Diagnostic report successfully copied to clipboard.")

    def _export_report_file(self):
        text = self._generate_report_text()
        patient_name = self.entry_name.get().strip() or "Patient"
        safe_name = "".join(c for c in patient_name if c.isalnum() or c in (" ", "_")).rstrip()
        safe_name = safe_name.replace(" ", "_")

        default_filename = f"Medical_Report_{safe_name}_{datetime.date.today().strftime('%Y%m%d')}.txt"

        filepath = filedialog.asksaveasfilename(
            parent=self.root,
            defaultextension=".txt",
            initialfile=default_filename,
            filetypes=[("Text Documents (*.txt)", "*.txt"), ("All Files (*.*)", "*.*")],
            title="Save Diagnostic Report As"
        )

        if not filepath:
            return

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Report Saved", f"Diagnostic report saved successfully to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save report: {str(e)}")


# ==============================================================================
# MAIN ENTRYPOINT
# ==============================================================================

def main():
    try:
        backend = MedicalMLBackend()
    except Exception as e:
        # Show error dialog if Tkinter can be initialized
        temp_root = tk.Tk()
        temp_root.withdraw()
        messagebox.showerror("Initialization Error", f"Failed to initialize machine learning backend:\n{str(e)}")
        temp_root.destroy()
        sys.exit(1)

    root = tk.Tk()
    app = ModernMedicalApp(root, backend)
    root.mainloop()


if __name__ == "__main__":
    main()
