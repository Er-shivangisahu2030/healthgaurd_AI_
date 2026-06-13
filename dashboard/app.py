
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

# ==========================
# PAGE CONFIG
# ==========================

st.set_page_config(
    page_title="HealthGuard AI",
    page_icon="🏥",
    layout="wide"
)

# ==========================
# LOAD MODEL
# ==========================

model = joblib.load("models/healthguard_rf_model.pkl")
feature_names = joblib.load("models/feature_names.pkl")

# ==========================
# TITLE
# ==========================

st.title("🏥 HealthGuard AI")
st.markdown(
    "### Intelligent Patient Monitoring and Risk Prioritization System"
)

# ==========================
# SIDEBAR INPUTS
# ==========================

st.sidebar.header("Patient Vital Signs")

temperature = st.sidebar.number_input(
    "Temperature (°F)",
    min_value=90.0,
    max_value=110.0,
    value=98.6
)

heartrate = st.sidebar.number_input(
    "Heart Rate (bpm)",
    min_value=30,
    max_value=250,
    value=80
)

resprate = st.sidebar.number_input(
    "Respiratory Rate",
    min_value=5,
    max_value=60,
    value=18
)

o2sat = st.sidebar.number_input(
    "SpO₂ (%)",
    min_value=50,
    max_value=100,
    value=98
)

sbp = st.sidebar.number_input(
    "Systolic BP",
    min_value=50,
    max_value=250,
    value=120
)

dbp = st.sidebar.number_input(
    "Diastolic BP",
    min_value=30,
    max_value=180,
    value=80
)

pain = st.sidebar.number_input(
    "Pain Score",
    min_value=0,
    max_value=10,
    value=0
)

gender = st.sidebar.selectbox(
    "Gender",
    ["F", "M"]
)

arrival_transport = st.sidebar.selectbox(
    "Arrival Transport",
    ["AMBULANCE", "OTHER", "UNKNOWN", "WALK IN"]
)

disposition = st.sidebar.selectbox(
    "Disposition",
    [
        "ADMITTED",
        "HOME",
        "TRANSFER",
        "ELOPED",
        "LEFT AGAINST MEDICAL ADVICE",
        "LEFT WITHOUT BEING SEEN"
    ]
)

# ==========================
# INPUT DATAFRAME
# ==========================

gender = 1 if gender == "M" else 0

input_df = pd.DataFrame({

    "temperature":[temperature],
    "heartrate":[heartrate],
    "resprate":[resprate],
    "o2sat":[o2sat],
    "sbp":[sbp],
    "dbp":[dbp],
    "pain":[pain],
    "gender":[gender],

    "arrival_transport_OTHER":
        [1 if arrival_transport=="OTHER" else 0],

    "arrival_transport_UNKNOWN":
        [1 if arrival_transport=="UNKNOWN" else 0],

    "arrival_transport_WALK IN":
        [1 if arrival_transport=="WALK IN" else 0],

    "disposition_ELOPED":
        [1 if disposition=="ELOPED" else 0],

    "disposition_HOME":
        [1 if disposition=="HOME" else 0],

    "disposition_LEFT AGAINST MEDICAL ADVICE":
        [1 if disposition=="LEFT AGAINST MEDICAL ADVICE" else 0],

    "disposition_LEFT WITHOUT BEING SEEN":
        [1 if disposition=="LEFT WITHOUT BEING SEEN" else 0],

    "disposition_TRANSFER":
        [1 if disposition=="TRANSFER" else 0]
})

input_df = input_df.reindex(
    columns=feature_names,
    fill_value=0
)

# ==========================
# PREDICTION
# ==========================

if st.button("🔍 Predict Patient Risk"):

    prediction = model.predict(input_df)[0]

    probabilities = model.predict_proba(input_df)[0]

    risk_score = round(
        np.max(probabilities) * 100,
        2
    )

    if risk_score >= 85:
        priority = "Critical"

    elif risk_score >= 70:
        priority = "High Risk"

    elif risk_score >= 50:
        priority = "Moderate"

    else:
        priority = "Low Risk"

    # ======================
    # METRICS
    # ======================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Predicted Acuity",
        prediction
    )

    col2.metric(
        "Risk Score",
        f"{risk_score}%"
    )

    col3.metric(
        "Priority Level",
        priority
    )

    # ======================
    # ALERTS
    # ======================

    if priority == "Critical":

        st.error(
            "🚨 Critical Patient Detected! Immediate Medical Attention Required."
        )

    elif priority == "High Risk":

        st.warning(
            "⚠ High Risk Patient. Continuous Monitoring Recommended."
        )

    else:

        st.success(
            "✅ Patient Condition Stable."
        )

    # ======================
    # PROBABILITY TABLE
    # ======================

    st.subheader("Prediction Probabilities")

    prob_df = pd.DataFrame({

        "Acuity Class": model.classes_,
        "Probability (%)":
            np.round(probabilities * 100, 2)

    })

    st.dataframe(
        prob_df,
        use_container_width=True
    )

    # ======================
    # PROBABILITY CHART
    # ======================

    fig = px.bar(
        prob_df,
        x="Acuity Class",
        y="Probability (%)",
        title="Acuity Prediction Probabilities"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================
# FOOTER
# ==========================

st.markdown("---")

st.markdown(
    """
    **HealthGuard AI**

    AI-Powered Remote Patient Monitoring and Risk Prioritization System

    Developed using Random Forest and MIMIC-IV Clinical Data
    """
)

