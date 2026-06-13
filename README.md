# HealthGuard AI

## Intelligent Patient Monitoring and Risk Prioritization System Using Random Forest

### Overview

HealthGuard AI is an AI-powered healthcare monitoring and patient prioritization system designed to assist healthcare professionals in identifying high-risk patients quickly and efficiently.

The system analyzes patient vital signs and emergency department information using a Random Forest Machine Learning model to predict patient acuity levels, generate risk scores, prioritize patients according to severity, and provide alerts for critical cases.

This project demonstrates how Artificial Intelligence can support emergency healthcare decision-making and improve patient management in hospitals and resource-constrained environments.

---

## Problem Statement

In emergency departments and healthcare facilities, healthcare professionals often need to make rapid decisions regarding patient severity and treatment priority.

Challenges include:

- Limited healthcare staff
- High patient volumes
- Delayed identification of critical patients
- Manual monitoring of patient conditions
- Resource constraints in rural healthcare settings

HealthGuard AI addresses these challenges by providing intelligent patient risk prediction and prioritization.

---

## Objectives

- Predict patient acuity levels using machine learning.
- Analyze patient vital signs automatically.
- Generate patient risk scores.
- Prioritize patients based on severity.
- Provide early warning alerts for critical cases.
- Assist healthcare professionals in clinical decision-making.

---

## System Architecture

```text
MIMIC-IV Clinical Dataset
            │
            ▼
     Data Preprocessing
            │
            ▼
   Feature Engineering
            │
            ▼
 Random Forest Classifier
            │
            ▼
   Acuity Prediction
            │
            ▼
     Risk Score Engine
            │
            ▼
 Patient Prioritization
            │
            ▼
      Alert System
            │
            ▼
   Streamlit Dashboard
```

---

## Dataset

### Dataset Source

MIMIC-IV Emergency Department (ED) Dataset

The original MIMIC-IV ED dataset is a large-scale, de-identified clinical dataset provided through PhysioNet. Access to the complete dataset requires credential verification, training certification, and acceptance of data usage agreements.

For this project, the MIMIC-IV Demo Dataset was used as a proof-of-concept implementation. The demo dataset contains a limited subset of patient records and is publicly available for educational and research purposes.

### Dataset Limitation

Because the project uses the MIMIC-IV Demo Dataset instead of the complete MIMIC-IV ED database:

- The number of patient records is significantly smaller.
- Some classes contain limited samples.
- Model performance is constrained by the available training data.

As a result, the current model achieves moderate predictive performance. Future work will involve training the system on the complete MIMIC-IV ED dataset after obtaining the necessary PhysioNet credentials, which is expected to improve model accuracy and robustness.

### Files Used

- triage.csv
- vitalsign.csv
- edstays.csv
- diagnosis.csv

### Important Features

| Feature           | Description                  |
| ----------------- | ---------------------------- |
| Temperature       | Patient body temperature     |
| Heart Rate        | Heart beats per minute       |
| Respiratory Rate  | Breathing rate               |
| SpO₂              | Oxygen saturation            |
| SBP               | Systolic blood pressure      |
| DBP               | Diastolic blood pressure     |
| Pain Score        | Patient pain level           |
| Gender            | Patient gender               |
| Arrival Transport | Mode of arrival              |
| Disposition       | Emergency department outcome |

### Target Variable

Acuity

Patient severity level assigned during triage.

| Acuity | Meaning     |
| ------ | ----------- |
| 1      | Critical    |
| 2      | Emergent    |
| 3      | Urgent      |
| 4      | Less Urgent |

---

## Data Preprocessing

The following preprocessing steps were performed:

- Merging triage and emergency department datasets
- Missing value handling
- Feature selection
- One-Hot Encoding
- Label Encoding
- Data cleaning
- Outlier inspection

### Missing Value Treatment

- Mean imputation for approximately normal distributions
- Median imputation for skewed numerical features
- Mode imputation for categorical features

---

## Machine Learning Model

### Algorithm

Random Forest Classifier

### Reason for Selection

- Robust against overfitting
- Handles mixed feature types
- Performs well on healthcare datasets
- Provides feature importance analysis
- Easy to interpret and explain

### Model Parameters

```python
RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    min_samples_split=5,
    random_state=42
)
```

---

## Model Performance

### Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

### Results

```text
Accuracy: 71.4%
```

The achieved accuracy reflects the limitations of the publicly available demo dataset rather than the limitations of the proposed system architecture.

The developed pipeline is designed to scale to the complete MIMIC-IV ED database, where larger training volumes and richer patient information are expected to improve predictive performance.

---

## Feature Importance

The most influential features identified by the Random Forest model are:

1. Heart Rate
2. Diastolic Blood Pressure
3. Systolic Blood Pressure
4. Temperature
5. Oxygen Saturation
6. Pain Score
7. Respiratory Rate

These features contributed most significantly to patient acuity prediction.

---

## Risk Scoring System

HealthGuard AI generates a risk score based on prediction confidence.

Example:

```text
Predicted Acuity: 2

Class Probabilities:

Acuity 1 → 10%
Acuity 2 → 82%
Acuity 3 → 8%

Risk Score = 82%
```

---

## Patient Prioritization

| Risk Score | Priority Level |
| ---------- | -------------- |
| 0-49       | Low Risk       |
| 50-69      | Moderate       |
| 70-84      | High Risk      |
| 85-100     | Critical       |

---

## Alert System

The system automatically generates alerts for high-risk and critical patients, helping healthcare professionals identify cases requiring immediate attention.

---

## Dashboard Features

Built using Streamlit.

### Features

- Patient Vital Sign Input
- Acuity Prediction
- Risk Score Calculation
- Priority Level Display
- Alert Generation
- Prediction Probability Visualization
- Feature Importance Analysis

---

## Technologies Used

| Component            | Technology   |
| -------------------- | ------------ |
| Programming Language | Python       |
| Machine Learning     | Scikit-Learn |
| Dashboard            | Streamlit    |
| Data Processing      | Pandas       |
| Numerical Computing  | NumPy        |
| Visualization        | Plotly       |
| Model Persistence    | Joblib       |

---

## Project Structure

```text
HealthGuardAI/
│
├── dashboard/
│   └── app.py
│
├── dataset/
│   ├── diagnosis.csv
│   ├── edstays.csv
│   ├── triage.csv
│   ├── vitalsign.csv
│   ├── healthguard_cleaned.csv
│   
│
├── models/
│   ├── healthguard_rf_model.pkl
│   ├── feature_names.pkl
│   └── gender_encoder.pkl
│
├── notebooks/
│   ├── explore_data.ipynb
│   └── feature_engineering.ipynb
│
├── README.md
├── requirements.txt
└── folder_creation.py
```

---

## Installation

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

---

## Future Scope

- Integration with wearable healthcare sensors
- Real-time patient monitoring
- Cloud deployment
- Mobile application support
- Electronic Health Record integration
- SMS and Email alert systems
- Deep Learning based prediction models
- Digital Health Twin implementation
- Training on the complete MIMIC-IV ED dataset

---

## Author

Shivangi Sahu

---

## License

This project is developed for academic, educational, and research purposes.
