import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="DSP Prediction App", layout="centered")
st.title("DSP Regression Prediction")

# 1. Check backend & PostgreSQL health via /health
try:
    health = requests.get(f"{API_URL}/health", timeout=2)
    if health.status_code == 200:
        data = health.json()
        st.success(f"API: {data['status']} | Database: {data['database']}")
    else:
        st.error(f"Database issue ({health.status_code}): {health.json().get('detail')}")
except requests.exceptions.RequestException:
    st.error("Cannot reach FastAPI backend. Ensure Uvicorn is running on port 8000.")

# 2. Prediction form -> POST /predict (expects status 201)
with st.form("prediction_form"):
    st.subheader("Enter Input Features")
    feature_1 = st.number_input("Feature 1", value=1.0, step=0.1)
    feature_2 = st.number_input("Feature 2", value=2.0, step=0.1)
    submitted = st.form_submit_button("Predict")

if submitted:
    payload = {
        "features": {
            "feature_1": feature_1,
            "feature_2": feature_2,
        }
    }
    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        if response.status_code in (200, 201):
            st.success("Prediction saved to PostgreSQL")
            st.json(response.json())
        elif response.status_code == 422:
            st.warning("Validation error—check payload schema:")
            st.json(response.json())
        else:
            st.error(f"API Error ({response.status_code}): {response.text}")
    except requests.exceptions.RequestException as e:
        st.error(f"Request failed: {e}")

# 3. Past predictions table -> GET /past-predictions
st.divider()
st.subheader("Past Predictions (PostgreSQL)")
limit = st.slider("Number of recent predictions", min_value=1, max_value=100, value=20)

try:
    history = requests.get(f"{API_URL}/past-predictions", params={"limit": limit}, timeout=5)
    if history.status_code == 200:
        records = history.json()
        if records:
            st.dataframe(records, use_container_width=True)
        else:
            st.info("No predictions stored yet.")
    else:
        st.error(f"Failed to load history ({history.status_code}): {history.text}")
except requests.exceptions.RequestException as e:
    st.error(f"Could not fetch past predictions: {e}")