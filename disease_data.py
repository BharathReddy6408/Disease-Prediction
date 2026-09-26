"""
Medical Knowledge Base for Symptom-Driven Disease & Drug Prediction System.
Provides clinical descriptions, recommended medications (drugs), precautions,
and urgency levels for all 41 diseases in the clinical dataset.
"""

DISEASE_INFO = {
    "(vertigo) Paroymsal  Positional Vertigo": {
        "display_name": "Benign Paroxysmal Positional Vertigo (BPPV)",
        "description": "An inner ear condition causing brief episodes of mild to intense dizziness triggered by specific changes in head position.",
        "medications": [
            "Meclizine (Antihistamine / Antivertigo)",
            "Dimenhydrinate (Dramamine)",
            "Betahistine (Microcirculation enhancer)",
            "Diazepam (Short-term vestibular suppressant)"
        ],
        "precautions": [
            "Perform vestibular rehabilitation (e.g., Epley maneuver under guidance).",
            "Avoid sudden head movements and sleeping flat on the affected side.",
            "Use extra pillows to elevate your head while resting.",
            "Take care while standing up from a sitting or lying position."
        ],
        "urgency": "Moderate"
    },
    "AIDS": {
        "display_name": "Acquired Immunodeficiency Syndrome (AIDS)",
        "description": "A chronic, potentially life-threatening condition caused by the Human Immunodeficiency Virus (HIV) damaging the immune system.",
        "medications": [
            "Antiretroviral Therapy (ART): Tenofovir + Lamivudine + Dolutegravir",
            "Efavirenz / Emtricitabine regimens",
            "Co-trimoxazole (Prophylaxis against opportunistic infections)",
            "Fluconazole (Antifungal protection)"
        ],
        "precautions": [
            "Strict adherence to daily Antiretroviral Therapy (ART) schedule.",
            "Practice safe sex and avoid sharing personal hygiene tools or needles.",
            "Maintain hygienic food preparation to avoid opportunistic infections.",
            "Regular viral load and CD4 cell count monitoring with a physician."
        ],
        "urgency": "Urgent"
    },
    "Acne": {
        "display_name": "Acne Vulgaris",
        "description": "A dermatological disorder occurring when hair follicles become plugged with sebum oil and dead skin cells, causing pimples and cysts.",
        "medications": [
            "Benzoyl Peroxide topical gel (2.5% - 5%)",
            "Salicylic Acid cleanser",
            "Tretinoin / Adapalene topical retinoid",
            "Clindamycin / Erythromycin topical antibiotic",
            "Oral Doxycycline (for moderate to severe inflammatory acne)"
        ],
        "precautions": [
            "Wash affected skin gently twice daily with a mild, non-comedogenic cleanser.",
            "Do not squeeze, pick, or pop pimples to prevent scarring and infection.",
            "Use oil-free sunscreens and non-greasy water-based cosmetics.",
            "Keep hair clean and avoid touching the face frequently."
        ],
        "urgency": "Routine"
    },
    "Alcoholic hepatitis": {
        "display_name": "Alcoholic Hepatitis",
        "description": "Acute or chronic inflammation of the liver induced by excessive, long-term alcohol consumption.",
        "medications": [
            "Prednisolone (Corticosteroid to suppress liver inflammation)",
            "Pentoxifylline (Alternative anti-inflammatory for high-risk patients)",
            "Thiamine (Vitamin B1) & Vitamin B-Complex supplements",
            "Lactulose (To prevent hepatic encephalopathy)"
        ],
        "precautions": [
            "Total and permanent cessation of alcohol consumption.",
            "Consume a high-calorie, balanced, nutrient-dense diet rich in proteins.",
            "Regular monitoring of liver enzymes, bilirubin, and coagulation markers.",
            "Seek medical addiction support and counseling programs."
        ],
        "urgency": "Urgent"
    },
    "Allergy": {
        "display_name": "Allergic Reaction",
        "description": "An immune system hypersensitivity response to foreign substances (allergens) such as pollen, dust, pet dander, or food items.",
        "medications": [
            "Cetirizine / Loratadine / Fexofenadine (Oral antihistamines)",
            "Fluticasone propionate (Nasal steroid spray)",
            "Montelukast (Leukotriene receptor antagonist)",
            "Hydrocortisone 1% topical cream (for allergic rash)"
        ],
        "precautions": [
            "Identify and avoid known environmental allergens and irritants.",
            "Keep living spaces well-ventilated and use HEPA air purifiers.",
            "Rinse nasal passages with saline spray after outdoor exposure.",
            "Seek immediate emergency care if breathing difficulty or throat swelling occurs."
        ],
        "urgency": "Routine"
    },
    "Arthritis": {
        "display_name": "Arthritis (Inflammatory Joint Disease)",
        "description": "Inflammation of one or more joints, causing persistent pain, stiffness, warmth, and restricted range of motion.",
        "medications": [
            "Ibuprofen / Naproxen (NSAIDs for pain and inflammation)",
            "Paracetamol (Acetaminophen for mild-to-moderate analgesia)",
            "Methotrexate / Sulfasalazine (DMARDs for rheumatoid forms)",
            "Topical Diclofenac gel"
        ],
        "precautions": [
            "Engage in low-impact physical exercise such as swimming or walking.",
            "Apply warm compresses before movement and cold packs for acute swelling.",
            "Maintain an optimal body weight to reduce mechanical joint strain.",
            "Incorporate ergonomic joint support tools and physical therapy."
        ],
        "urgency": "Moderate"
    },
    "Bronchial Asthma": {
        "display_name": "Bronchial Asthma",
        "description": "A chronic airway condition characterized by reversible bronchospasms, mucosal edema, wheezing, and episodic shortness of breath.",
        "medications": [
            "Salbutamol / Albuterol (Short-acting Beta-agonist rescue inhaler)",
            "Budesonide / Fluticasone (Inhaled corticosteroid controller)",
            "Formoterol / Salmeterol (Long-acting bronchodilator)",
            "Montelukast sodium (Leukotriene modifier)"
        ],
        "precautions": [
            "Always keep a rescue inhaler readily accessible at all times.",
            "Avoid environmental triggers: tobacco smoke, cold air, strong perfumes, and pollen.",
            "Monitor peak expiratory flow rate (PEFR) regularly at home.",
            "Formulate and follow a personalized Asthma Action Plan with your doctor."
        ],
        "urgency": "Urgent"
    },
    "Cervical spondylosis": {
        "display_name": "Cervical Spondylosis",
        "description": "Age-related wear and tear affecting the spinal disks and vertebrae of the cervical neck region, leading to stiffness and radiating pain.",
        "medications": [
            "Diclofenac / Aceclofenac (Anti-inflammatory NSAIDs)",
            "Thiocolchicoside / Cyclobenzaprine (Muscle relaxants)",
            "Pregabalin / Gabapentin (for radiating neuropathic tingling)",
            "Methylcobalamin (Vitamin B12 nerve regeneration support)"
        ],
        "precautions": [
            "Maintain proper ergonomic posture when working at computers or reading.",
            "Perform gentle isometric neck strengthening exercises regularly.",
            "Use an orthopedic cervical support pillow while sleeping.",
            "Avoid carrying heavy loads on shoulders or sudden neck jerking."
        ],
        "urgency": "Moderate"
    },
    "Chicken pox": {
        "display_name": "Varicella (Chickenpox)",
        "description": "A highly contagious viral infection caused by the Varicella-Zoster virus, causing an itchy vesicular rash and fever.",
        "medications": [
            "Acyclovir / Valacyclovir (Oral antiviral medication)",
            "Paracetamol (for fever relief — NEVER give Aspirin to children)",
            "Calamine lotion (Topical soothing lotion for rash)",
            "Cetirizine (to alleviate intense nocturnal itching)"
        ],
        "precautions": [
            "Isolate the patient until all skin blisters have completely scabbed over.",
            "Trim fingernails short to prevent skin excoriation and secondary bacterial infection.",
            "Take lukewarm baths with colloidal oatmeal or baking soda.",
            "Wear loose, soft, breathable cotton clothing."
        ],
        "urgency": "Moderate"
    },
    "Chronic cholestasis": {
        "display_name": "Chronic Cholestasis",
        "description": "A sustained impairment or reduction of bile flow from the liver into the duodenum, leading to pruritus, jaundice, and malabsorption.",
        "medications": [
            "Ursodeoxycholic Acid (UDCA / Ursodiol)",
            "Cholestyramine (Bile acid sequestrant for severe itching)",
            "Rifampicin (Adjunct treatment for refractory pruritus)",
            "Fat-soluble vitamin supplementation (Vitamins A, D, E, K)"
        ],
        "precautions": [
            "Follow a balanced low-fat diet and stay adequately hydrated.",
            "Avoid alcohol and hepatotoxic over-the-counter medications.",
            "Moisturize skin frequently to alleviate itching from bile salt deposition.",
            "Periodic liver function tests and abdominal ultrasound check-ups."
        ],
        "urgency": "Urgent"
    },
    "Common Cold": {
        "display_name": "Common Cold (Acute Viral Rhinitis)",
        "description": "A mild, self-limiting viral infection primarily affecting the upper respiratory mucosal membranes, caused by rhinoviruses.",
        "medications": [
            "Paracetamol / Ibuprofen (for headache, sore throat, and low-grade fever)",
            "Pseudoephedrine / Phenylephrine (Nasal decongestant)",
            "Dextromethorphan (for dry irritating cough)",
            "Vitamin C, Zinc lozenges, and Saline nasal irrigation drops"
        ],
        "precautions": [
            "Drink abundant warm fluids: herbal tea, broths, and lukewarm water.",
            "Inhale steam twice daily to relieve sinus congestion.",
            "Rest adequately to assist your immune system in clearing the virus.",
            "Practice frequent hand hygiene to prevent spreading infection to others."
        ],
        "urgency": "Routine"
    },
    "Dengue": {
        "display_name": "Dengue Fever",
        "description": "A mosquito-borne flavivirus infection causing sudden high fever, retro-orbital pain, severe arthralgia, and risk of thrombocytopenia.",
        "medications": [
            "Paracetamol (Safe antipyretic for fever and pain)",
            "Oral Rehydration Salts (ORS) / Intravenous electrolyte fluids",
            "Papaya leaf extract formulation (traditional platelet adjunct)",
            "NOTE: DO NOT USE Aspirin, Ibuprofen, or other NSAIDs due to bleeding risks"
        ],
        "precautions": [
            "Strict bed rest and aggressive oral hydration with ORS, coconut water, and juices.",
            "Monitor platelet counts and hematocrit daily via complete blood counts (CBC).",
            "Use mosquito netting and repellent lotions to break transmission cycles.",
            "Rush to hospital immediately if persistent vomiting, abdominal pain, or bleeding occurs."
        ],
        "urgency": "Urgent"
    },
    "Diabetes ": {
        "display_name": "Diabetes Mellitus",
        "description": "A chronic metabolic condition marked by elevated blood glucose levels resulting from insulin deficiency, resistance, or both.",
        "medications": [
            "Metformin (First-line biguanide oral antihyperglycemic)",
            "Glimepiride / Gliclazide (Sulfonylureas)",
            "Dapagliflozin / Empagliflozin (SGLT2 inhibitors)",
            "Insulin therapy (Glargine, Aspart, Regular insulin as indicated)"
        ],
        "precautions": [
            "Monitor fasting and post-prandial blood sugar levels regularly.",
            "Adopt a low-glycemic, high-fiber diet avoiding refined sugars and soda.",
            "Engage in at least 30 minutes of aerobic exercise 5 days a week.",
            "Perform daily foot examinations and maintain annual diabetic eye checks."
        ],
        "urgency": "Moderate"
    },
    "Dimorphic hemmorhoids(piles)": {
        "display_name": "Hemorrhoids (Piles)",
        "description": "Swollen and inflamed veins in the lower rectum and anus that can cause painful defecation, pruritus, and bright red bleeding.",
        "medications": [
            "Hydrocortisone + Lidocaine topical rectal ointment/suppositories",
            "Micronized Purified Flavonoid Fraction (Daflon / Diosmin-Hesperidin)",
            "Docusate sodium / Ispaghula husk (Psyllium stool softeners)",
            "Paracetamol (for mild perianal discomfort)"
        ],
        "precautions": [
            "Increase dietary fiber intake (whole grains, vegetables, flaxseeds).",
            "Drink 2.5 to 3 liters of water daily to keep stools soft and regular.",
            "Take warm sitz baths (soaking perianal region in warm water for 15 mins).",
            "Avoid straining during bowel movements or sitting on toilets for extended periods."
        ],
        "urgency": "Routine"
    },
    "Drug Reaction": {
        "display_name": "Adverse Drug Reaction",
        "description": "An unintended, allergic or adverse immunological response triggered by exposure to a pharmaceutical substance.",
        "medications": [
            "Diphenhydramine / Cetirizine (Antihistamines to relieve hives and itch)",
            "Prednisone / Hydrocortisone (Oral or IV corticosteroid for inflammation)",
            "Epinephrine auto-injector (IM for severe anaphylactic reactions)",
            "Calamine lotion for cutaneous relief"
        ],
        "precautions": [
            "Immediately stop taking the suspected inciting medication under clinical advice.",
            "Seek emergency medical evaluation if experiencing lip swelling or wheezing.",
            "Document the allergen name on a medical alert card or bracelet.",
            "Avoid cross-reactive drug classes in future medical consultations."
        ],
        "urgency": "Urgent"
    },
    "Fungal infection": {
        "display_name": "Cutaneous Fungal Infection (Tinea / Dermatomycosis)",
        "description": "A superficial fungal infection affecting the epidermal layers of the skin, hair, or nails, causing ring-like itching plaques.",
        "medications": [
            "Clotrimazole 1% / Terbinafine 1% topical antifungal cream",
            "Fluconazole 150 mg oral capsules",
            "Ketoconazole antifungal cleansing shampoo / wash",
            "Miconazole topical dusting powder"
        ],
        "precautions": [
            "Keep the affected skin areas thoroughly clean and dry.",
            "Wear loose, breathable 100% cotton clothing and change undergarments daily.",
            "Do not share personal towels, soaps, bedsheets, or grooming instruments.",
            "Continue applying topical treatment for 1-2 weeks after visible lesions clear."
        ],
        "urgency": "Routine"
    },
    "GERD": {
        "display_name": "Gastroesophageal Reflux Disease (GERD)",
        "description": "A digestive disorder where stomach acid or bile repeatedly flows back into the esophagus, irritating the lining and causing heartburn.",
        "medications": [
            "Omeprazole / Pantoprazole / Esomeprazole (Proton pump inhibitors)",
            "Famotidine (H2 receptor antagonist)",
            "Antacid suspensions (Magnesium hydroxide / Aluminium hydroxide)",
            "Sodium alginate barrier chewables (Gaviscon)"
        ],
        "precautions": [
            "Avoid lying down for at least 2 to 3 hours following meal consumption.",
            "Elevate the head of your bed by 6 to 8 inches while sleeping.",
            "Avoid spicy, greasy, citrusy foods, chocolate, caffeine, and carbonation.",
            "Eat smaller, more frequent meals rather than large, heavy dinners."
        ],
        "urgency": "Routine"
    },
    "Gastroenteritis": {
        "display_name": "Acute Gastroenteritis (Stomach Flu)",
        "description": "Inflammation of the gastrointestinal tract involving both the stomach and small intestine, causing watery diarrhea and vomiting.",
        "medications": [
            "Oral Rehydration Salts (ORS) solution (Primary cornerstone therapy)",
            "Ondansetron (Antiemetic for persistent vomiting)",
            "Zinc supplementation (20 mg daily for intestinal mucosal repair)",
            "Probiotics (Lactobacillus rhamnosus GG, Saccharomyces boulardii)",
            "Avoid non-specific antimotility agents (Loperamide) in infectious bloody diarrhea"
        ],
        "precautions": [
            "Continuously replenish lost fluids with small, frequent sips of ORS.",
            "Adopt the BRAT diet (Bananas, Rice, Applesauce, Toast) once tolerated.",
            "Wash hands thoroughly with soap after restroom visits and before food prep.",
            "Seek urgent medical attention if signs of severe dehydration arise."
        ],
        "urgency": "Moderate"
    },
    "Heart attack": {
        "display_name": "Myocardial Infarction (Heart Attack)",
        "description": "A critical emergency occurring when blood flow to a coronary artery is severely diminished or obstructed, causing myocardial tissue ischemia.",
        "medications": [
            "Aspirin 300 mg chewable tablet (Immediate antiplatelet therapy)",
            "Nitroglycerin sublingual spray / tablets (Vasodilator)",
            "Clopidogrel / Ticagrelor (Secondary antiplatelet)",
            "Atorvastatin 80 mg high-intensity statin",
            "Emergency Thrombolytic therapy (Tenecteplase / Alteplase) or Primary PCI"
        ],
        "precautions": [
            "IMMEDIATELY CALL EMERGENCY MEDICAL SERVICES (911 / 112) WITHOUT DELAY.",
            "Have the patient rest in a comfortable seated position with loosened clothes.",
            "Chew one adult aspirin tablet immediately unless allergic.",
            "Never attempt to drive oneself to the hospital during chest distress."
        ],
        "urgency": "Emergency"
    },
    "Hepatitis B": {
        "display_name": "Chronic / Acute Hepatitis B",
        "description": "A viral infection of the liver caused by HBV, transmitted through blood and body fluids, potentially leading to chronic cirrhosis or carcinoma.",
        "medications": [
            "Tenofovir disoproxil fumarate / Tenofovir alafenamide (Antiviral)",
            "Entecavir (Potent nucleoside reverse transcriptase inhibitor)",
            "Pegylated Interferon alfa-2a (Immune modulating therapy)",
            "Liver protective silymarin antioxidant supplements"
        ],
        "precautions": [
            "Ensure household members and sexual partners receive the Hepatitis B vaccine.",
            "Strictly avoid all alcohol and hepatotoxic medications.",
            "Never share toothbrushes, razors, or medical injection supplies.",
            "Regular surveillance every 6 months with liver ultrasound and AFP serum test."
        ],
        "urgency": "Urgent"
    },
    "Hepatitis C": {
        "display_name": "Hepatitis C Infection",
        "description": "A blood-borne viral infection caused by the Hepatitis C virus (HCV) attacking hepatic tissue, often asymptomatic until advanced stages.",
        "medications": [
            "Sofosbuvir + Velpatasvir (Epclusa - Pan-genotypic Direct Acting Antiviral)",
            "Ledipasvir + Sofosbuvir (Harvoni)",
            "Glecaprevir + Pibrentasvir (Mavyret)",
            "Antioxidants and nutritional support"
        ],
        "precautions": [
            "Complete the full 8-12 week course of direct-acting antiviral pills as prescribed.",
            "Refrain completely from alcoholic beverages to preserve liver integrity.",
            "Eat a balanced diet rich in leafy greens, lean proteins, and whole grains.",
            "Screen for Hepatitis A and B and receive protective vaccines if non-immune."
        ],
        "urgency": "Urgent"
    },
    "Hepatitis D": {
        "display_name": "Hepatitis D (Delta Hepatitis)",
        "description": "A serious liver infection caused by the Hepatitis D virus (HDV) that only replicates in individuals concurrently infected with Hepatitis B.",
        "medications": [
            "Pegylated Interferon Alfa-2a (Weekly subcutaneous injection)",
            "Bulevirtide (Novel entry inhibitor approved in select guidelines)",
            "Underlying HBV antivirals (Tenofovir / Entecavir)"
        ],
        "precautions": [
            "Must be managed under specialized gastroenterology and hepatology care.",
            "Avoid sharing personal razors, needles, or blood-contacting items.",
            "Abstain strictly from alcohol and unauthorized herbal tonics.",
            "Perform regular liver stiffness elastography (FibroScan) assessments."
        ],
        "urgency": "Urgent"
    },
    "Hepatitis E": {
        "display_name": "Hepatitis E Infection",
        "description": "An enterically transmitted acute viral hepatitis caused by HEV, predominantly spread via ingestion of fecal-contaminated drinking water.",
        "medications": [
            "Supportive hydration and symptomatic therapy (Majority of cases resolve spontaneously)",
            "Ribavirin (for persistent or severe infections in immunocompromised patients)",
            "Oral rehydration solutions and vitamin supplements"
        ],
        "precautions": [
            "Strictly consume only boiled, purified, or bottled drinking water.",
            "Ensure all pork, game meats, and shellfish are thoroughly cooked.",
            "Pregnant women must seek immediate hospitalization due to high complication rates.",
            "Practice thorough hand washing before food handling and dining."
        ],
        "urgency": "Urgent"
    },
    "Hypertension ": {
        "display_name": "Hypertension (High Blood Pressure)",
        "description": "A prevalent cardiovascular condition where systemic arterial pressure remains chronically elevated above normal baseline (>= 130/80 mmHg).",
        "medications": [
            "Amlodipine (Calcium channel blocker)",
            "Telmisartan / Losartan (Angiotensin II receptor blocker - ARB)",
            "Enalapril / Ramipril (ACE inhibitor)",
            "Hydrochlorothiazide (Thiazide diuretic)",
            "Atenolol / Metoprolol (Beta-blocker)"
        ],
        "precautions": [
            "Adopt the DASH (Dietary Approaches to Stop Hypertension) diet low in sodium (<2g/day).",
            "Perform at least 30 minutes of moderate cardiovascular exercise most days.",
            "Practice mindfulness, yoga, or relaxation techniques to manage mental stress.",
            "Limit caffeine, eliminate tobacco, and measure blood pressure daily at rest."
        ],
        "urgency": "Moderate"
    },
    "Hyperthyroidism": {
        "display_name": "Hyperthyroidism",
        "description": "Overactivity of the thyroid gland resulting in excessive production and secretion of thyroid hormones (T3 and T4), speeding up body metabolism.",
        "medications": [
            "Methimazole / Carbimazole (Thionamide antithyroid drug)",
            "Propylthiouracil (PTU - preferred in first trimester pregnancy)",
            "Propranolol / Atenolol (Beta-blockers to control tachycardia and tremors)",
            "Radioactive Iodine (RAI) therapy or surgical thyroidectomy as definitive options"
        ],
        "precautions": [
            "Avoid excess dietary iodine (kelp, seaweed, iodized salt in excess).",
            "Monitor pulse rate and seek urgent care if heart rate exceeds 110 bpm at rest.",
            "Protect eyes with lubricating drops and sunglasses if thyroid eye symptoms present.",
            "Perform serial thyroid function panel tests every 4-8 weeks while titrating meds."
        ],
        "urgency": "Moderate"
    },
    "Hypoglycemia": {
        "display_name": "Hypoglycemia (Low Blood Glucose)",
        "description": "An acute metabolic state where blood sugar levels drop below safe thresholds (typically < 70 mg/dL), provoking shakiness and mental confusion.",
        "medications": [
            "Fast-acting oral glucose: 15-20g simple carbohydrates (glucose tablets, juice)",
            "Dextrose 25% or 50% intravenous infusion (for severe inpatient cases)",
            "Glucagon nasal powder (Baqsimi) or subcutaneous emergency injection kit"
        ],
        "precautions": [
            "Follow the '15-15 Rule': Eat 15g fast sugars, wait 15 mins, and recheck glucose.",
            "Always carry glucose chews, candy, or dextrose packs when leaving home.",
            "Never skip or postpone planned meals, especially after taking diabetes medication.",
            "Inform family, peers, and coworkers about hypoglycemia signs and emergency glucagon."
        ],
        "urgency": "Urgent"
    },
    "Hypothyroidism": {
        "display_name": "Hypothyroidism (Underactive Thyroid)",
        "description": "A disorder where the thyroid gland does not produce sufficient thyroid hormones, slowing physiological metabolism, causing lethargy and cold intolerance.",
        "medications": [
            "Levothyroxine sodium (Synthetic T4 hormone replacement, e.g., Synthroid / Eltroxin)",
            "Liothyronine sodium (Synthetic T3, used in specialized combination regimens)",
            "Vitamin D and Selenium adjunct supplements"
        ],
        "precautions": [
            "Take Levothyroxine tablet first thing every morning on an empty stomach with plain water.",
            "Wait at least 30-60 minutes before having breakfast, coffee, or calcium/iron pills.",
            "Get serum TSH and Free T4 tested every 6 to 12 months for dosage titration.",
            "Engage in regular physical activities to boost metabolic energy and prevent weight gain."
        ],
        "urgency": "Routine"
    },
    "Impetigo": {
        "display_name": "Impetigo (Contagious Pyoderma)",
        "description": "A highly contagious bacterial skin infection caused by Staphylococcus or Streptococcus, causing honey-colored crusted erosions.",
        "medications": [
            "Mupirocin 2% topical ointment",
            "Fusidic acid topical cream",
            "Oral Cephalexin / Amoxicillin-Clavulanate (for widespread or bullous impetigo)",
            "Chlorhexidine antiseptic skin wash"
        ],
        "precautions": [
            "Soak crusts gently in warm soapy water before applying antibacterial ointment.",
            "Keep the infected lesions covered with clean gauze to prevent scratching.",
            "Wash all bath towels, bed linens, and clothing daily in hot water.",
            "Keep child or patient home from school or daycare until 24 hours of antibiotics."
        ],
        "urgency": "Routine"
    },
    "Jaundice": {
        "display_name": "Jaundice (Hyperbilirubinemia)",
        "description": "Yellowish pigmentation of the skin, sclerae, and mucous membranes caused by excessive accumulation of bilirubin in bodily tissues.",
        "medications": [
            "Ursodeoxycholic Acid (UDCA - to improve biliary secretion)",
            "Silymarin / Milk Thistle extract (Hepatoprotective agent)",
            "Intravenous fluids and electrolyte replenishment",
            "Etiology-specific therapy (treating underlying gallstones, hepatitis, or hemolysis)"
        ],
        "precautions": [
            "Consume a clean, light, digestible carbohydrate-rich diet (fruits, porridge).",
            "Strictly avoid oily, fried, heavily spiced dishes, and all alcoholic beverages.",
            "Rest adequately to assist metabolic hepatic clearance.",
            "Undergo comprehensive diagnostic tests (LFT, abdominal sonography) to locate root cause."
        ],
        "urgency": "Moderate"
    },
    "Malaria": {
        "display_name": "Malaria",
        "description": "A parasitic infection transmitted via bites of female Anopheles mosquitoes, characterized by periodic chills, spikes of high fever, and diaphoresis.",
        "medications": [
            "Artemether + Lumefantrine (Coartem - Artemisinin Combination Therapy)",
            "Artesunate injection (for severe complicated falciparum malaria)",
            "Chloroquine phosphate (for chloroquine-sensitive P. vivax strains)",
            "Primaquine phosphate (to eliminate hypnozoites and prevent relapse)",
            "Paracetamol (for symptomatic fever control)"
        ],
        "precautions": [
            "Complete the entire prescribed course of antimalarials without skipping doses.",
            "Sleep under insecticide-treated bed nets (ITNs) and apply DEET insect repellents.",
            "Eliminate standing water pools around residential quarters to curb mosquito breeding.",
            "Stay well-hydrated and monitor for hemolytic anemia or dark urine."
        ],
        "urgency": "Urgent"
    },
    "Migraine": {
        "display_name": "Migraine Headache",
        "description": "A neurological condition marked by recurrent, intense throbbing unilateral headaches often accompanied by nausea, photophobia, and phonophobia.",
        "medications": [
            "Sumatriptan / Zolmitriptan (5-HT1B/1D receptor agonist triptans)",
            "Naproxen sodium / Ibuprofen (NSAIDs for acute attacks)",
            "Domperidone / Metoclopramide (Antiemetics to enhance drug absorption)",
            "Propranolol / Topiramate / Amitriptyline (Preventative prophylactic medications)"
        ],
        "precautions": [
            "Rest in a quiet, dark, well-ventilated room at the earliest sign of headache aura.",
            "Apply a cold gel pack to the forehead or temples.",
            "Maintain consistent sleep schedules and avoid skipping regular meals.",
            "Identify personal triggers: aged cheeses, MSG, nitrates, flashing lights, or stress."
        ],
        "urgency": "Routine"
    },
    "Osteoarthristis": {
        "display_name": "Osteoarthritis",
        "description": "Degenerative joint disease caused by the progressive breakdown of articular cartilage and underlying subchondral bone, causing joint crepitus.",
        "medications": [
            "Paracetamol (Acetaminophen - first-line baseline analgesic)",
            "Topical Diclofenac or Capsaicin gel",
            "Celecoxib / Etoricoxib (COX-2 selective NSAIDs)",
            "Glucosamine & Chondroitin sulfate supplements",
            "Intra-articular Hyaluronic acid or corticosteroid injections"
        ],
        "precautions": [
            "Maintain a healthy body weight to reduce mechanical load on weight-bearing joints.",
            "Engage in non-impact exercises like stationary cycling, aqua aerobics, and tai chi.",
            "Use walking canes, braces, or supportive footwear with shock-absorbing insoles.",
            "Apply warm compresses to loosen stiff joints before routine morning activity."
        ],
        "urgency": "Moderate"
    },
    "Paralysis (brain hemorrhage)": {
        "display_name": "Paralysis / Hemorrhagic Stroke",
        "description": "Loss of muscle function and sensorimotor control resulting from acute bleeding into brain parenchyma, requiring immediate emergency intervention.",
        "medications": [
            "Mannitol / Hypertonic Saline (Osmotherapy to reduce intracranial pressure)",
            "Nicardipine / Labetalol (Intravenous blood pressure control)",
            "Phytonadione (Vitamin K) / PCC (Reversal of anticoagulant drugs if indicated)",
            "Phenytoin / Levetiracetam (Anticonvulsant seizure prophylaxis)"
        ],
        "precautions": [
            "CALL EMERGENCY MEDICAL SERVICES IMMEDIATELY - 'TIME IS BRAIN'.",
            "Keep patient flat on their side (recovery position) if vomiting to protect airway.",
            "Do not administer food, water, or oral medications due to aspiration choking risks.",
            "Initiate intensive physical, occupational, and speech rehabilitation post-stabilization."
        ],
        "urgency": "Emergency"
    },
    "Peptic ulcer diseae": {
        "display_name": "Peptic Ulcer Disease",
        "description": "Painful sores or erosions developing on the inner mucosal lining of the stomach (gastric) or upper small intestine (duodenal).",
        "medications": [
            "Pantoprazole / Rabeprazole / Omeprazole (Proton Pump Inhibitors)",
            "H. pylori Eradication Kit: Clarithromycin + Amoxicillin + PPI",
            "Sucralfate suspension (Cytoprotective mucosal coating agent)",
            "Bismuth subsalicylate (Antibacterial and protective adjunct)"
        ],
        "precautions": [
            "Completely avoid NSAID painkillers (Aspirin, Ibuprofen) which erode stomach lining.",
            "Abstain from smoking, alcohol, and excessive caffeinated drinks.",
            "Eat smaller, balanced meals and avoid eating within 2 hours of bedtime.",
            "Manage chronic psychological stress through relaxation techniques."
        ],
        "urgency": "Moderate"
    },
    "Pneumonia": {
        "display_name": "Pneumonia",
        "description": "An inflammatory infection of the pulmonary alveoli in one or both lungs, which become consolidated with fluid or purulent exudate.",
        "medications": [
            "Amoxicillin-Clavulanate / Azithromycin (Empiric outpatient antibiotics)",
            "Levofloxacin / Ceftriaxone (Broad-spectrum respiratory fluoroquinolone/cephalosporin)",
            "Guaifenesin (Expectorant cough syrup to clear airway mucus)",
            "Paracetamol (for fever and pleuritic discomfort)",
            "Supplemental Oxygen therapy in hypoxic patients"
        ],
        "precautions": [
            "Complete the entire antibiotic regimen strictly as prescribed by your doctor.",
            "Drink plenty of fluids (warm water, broths) to thin tenacious respiratory secretions.",
            "Perform deep breathing exercises and use an incentive spirometer.",
            "Seek urgent hospitalization if oxygen saturation (SpO2) falls below 94%."
        ],
        "urgency": "Urgent"
    },
    "Psoriasis": {
        "display_name": "Psoriasis",
        "description": "A chronic autoimmune skin disorder that accelerates skin cell life cycles, causing cells to rapidly build up into thick, silvery-scaled itchy plaques.",
        "medications": [
            "Clobetasol propionate / Betamethasone (Potent topical corticosteroids)",
            "Calcipotriene (Vitamin D3 analog topical)",
            "Coal tar shampoo / ointments",
            "Methotrexate / Cyclosporine / Biologics (Adalimumab) for extensive disease"
        ],
        "precautions": [
            "Apply thick, fragrance-free emollient moisturizers immediately after bathing.",
            "Get brief, controlled natural sunlight exposure (phototherapy).",
            "Avoid dry, cold weather, skin injuries (scratches), and emotional stress.",
            "Avoid smoking and heavy alcohol consumption, which trigger severe flare-ups."
        ],
        "urgency": "Routine"
    },
    "Tuberculosis": {
        "display_name": "Tuberculosis (Pulmonary TB)",
        "description": "A serious, communicable bacterial disease caused by Mycobacterium tuberculosis primarily affecting lung parenchyma.",
        "medications": [
            "DOTS 4-Drug Intensive Regimen: Isoniazid (INH)",
            "Rifampicin (RIF)",
            "Pyrazinamide (PZA)",
            "Ethambutol (EMB)",
            "Pyridoxine (Vitamin B6) to prevent INH-induced peripheral neuropathy"
        ],
        "precautions": [
            "Strictly adhere to the complete 6-to-9 month DOTS regimen without missing doses.",
            "Wear a medical mask (N95) in crowded spaces during the first few weeks of therapy.",
            "Ensure the patient's room is well-ventilated with abundant direct sunlight.",
            "Periodic sputum smear microscopy and liver function tests throughout therapy."
        ],
        "urgency": "Urgent"
    },
    "Typhoid": {
        "display_name": "Typhoid Fever (Enteric Fever)",
        "description": "A systemic bacterial infection caused by Salmonella enterica serotype Typhi, transmitted through contaminated food or drinking water.",
        "medications": [
            "Azithromycin 500mg once daily for 7 days",
            "Ceftriaxone 2g IV/IM (First line for complicated/resistant cases)",
            "Ciprofloxacin / Ofloxacin (where local susceptibility is documented)",
            "Oral Rehydration Salts (ORS) and Paracetamol for fever spikes"
        ],
        "precautions": [
            "Strictly consume only boiled or reliably filtered water.",
            "Eat warm, thoroughly cooked, hygienic, soft, easily digestible foods.",
            "Wash hands meticulously with soap before meals and after using the toilet.",
            "Complete the entire antibiotic regimen to prevent chronic asymptomatic carrier state."
        ],
        "urgency": "Urgent"
    },
    "Urinary tract infection": {
        "display_name": "Urinary Tract Infection (UTI / Cystitis)",
        "description": "An infection of the urinary system (most commonly bladder and urethra) caused predominantly by uropathogenic Escherichia coli.",
        "medications": [
            "Nitrofurantoin monohydrate / macrocrystals (100 mg twice daily)",
            "Trimethoprim-Sulfamethoxazole (Bactrim / Cotrimoxazole)",
            "Fosfomycin trometamol (Single-dose 3g sachet)",
            "Phenazopyridine (Urinary tract analgesic to relieve dysuria burning)"
        ],
        "precautions": [
            "Drink copious amounts of plain water (2.5 to 3 liters daily) to flush bacteria.",
            "Urinate promptly when the urge arises and completely empty the bladder.",
            "Always wipe from front to back after urination to prevent bacterial contamination.",
            "Avoid irritating feminine hygiene sprays, scented bubble baths, and douches."
        ],
        "urgency": "Routine"
    },
    "Varicose veins": {
        "display_name": "Varicose Veins (Chronic Venous Insufficiency)",
        "description": "Enlarged, tortuous, and swollen superficial veins, commonly in the legs, caused by incompetent venous valves and venous hypertension.",
        "medications": [
            "Micronized Purified Flavonoid Fraction (MPFF - Daflon 500mg)",
            "Horse Chestnut Seed Extract (Aescin venotonic supplement)",
            "Paracetamol or low-dose NSAIDs for aching discomfort",
            "Topical Heparin sodium gel for superficial thrombophlebitis"
        ],
        "precautions": [
            "Wear graduated medical compression stockings (Class 2) during active hours.",
            "Elevate legs above heart level for 15-20 minutes several times each day.",
            "Avoid prolonged uninterrupted standing or sitting in one place.",
            "Engage in regular calf-activating exercises such as brisk walking and swimming."
        ],
        "urgency": "Routine"
    },
    "hepatitis A": {
        "display_name": "Hepatitis A Infection",
        "description": "An acute, highly contagious liver infection caused by the Hepatitis A virus (HAV), contracted via ingestion of contaminated food or water.",
        "medications": [
            "Supportive therapy: Electrolyte rehydration solutions (ORS)",
            "Antiemetics (Metoclopramide / Domperidone for nausea)",
            "Multivitamin syrup / capsules",
            "NOTE: There is no specific antiviral; liver heals spontaneously within weeks"
        ],
        "precautions": [
            "Consume a wholesome, easily digestible diet with plenty of fluids and carbs.",
            "Abstain strictly from alcohol and unauthorized over-the-counter painkillers.",
            "Practice meticulous hand hygiene with soap and water after using bathrooms.",
            "Ensure contacts receive the post-exposure Hepatitis A vaccine or immunoglobulin."
        ],
        "urgency": "Moderate"
    }
}


# Pre-configured test cases for easy one-click demonstration in viva/presentations
PRESET_CASES = {
    "Diabetes": {
        "symptoms": ["fatigue", "weight_loss", "restlessness", "lethargy", "irregular_sugar_level", "increased_appetite", "polyuria"],
        "patient": {"name": "John Doe", "age": "48", "gender": "Male"}
    },
    "Hypertension": {
        "symptoms": ["headache", "chest_pain", "dizziness", "loss_of_balance", "lack_of_concentration"],
        "patient": {"name": "Alice Smith", "age": "54", "gender": "Female"}
    },
    "Malaria": {
        "symptoms": ["chills", "vomiting", "high_fever", "sweating", "headache", "nausea", "muscle_pain"],
        "patient": {"name": "Robert Brown", "age": "32", "gender": "Male"}
    },
    "Dengue": {
        "symptoms": ["skin_rash", "chills", "joint_pain", "vomiting", "high_fever", "headache", "loss_of_appetite", "pain_behind_the_eyes"],
        "patient": {"name": "Emily Clark", "age": "26", "gender": "Female"}
    },
    "Common Cold": {
        "symptoms": ["continuous_sneezing", "chills", "fatigue", "cough", "high_fever", "headache", "swelled_lymph_nodes", "malaise", "phlegm", "throat_irritation", "runny_nose", "congestion", "chest_pain", "loss_of_smell"],
        "patient": {"name": "David Wilson", "age": "21", "gender": "Male"}
    },
    "Fungal Infection": {
        "symptoms": ["itching", "skin_rash", "nodal_skin_eruptions", "dischromic _patches"],
        "patient": {"name": "Sarah Davis", "age": "29", "gender": "Female"}
    },
    "Bronchial Asthma": {
        "symptoms": ["fatigue", "cough", "high_fever", "breathlessness", "mucoid_sputum"],
        "patient": {"name": "Michael Johnson", "age": "37", "gender": "Male"}
    }
}
