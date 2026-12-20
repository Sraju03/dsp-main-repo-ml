
import streamlit as st

from utils.api import check_api

st.set_page_config(
    page_title="Real Estate AI",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Real Estate Prediction System")

st.markdown("""
Welcome to the Real Estate AI application.

Use the navigation sidebar to access:

- **Prediction:** Predict house sale prices and monthly rent.
- **Past Predictions:** Review previously generated predictions.
""")

st.divider()

st.subheader("System Status")

if check_api():
    st.success("FastAPI is connected successfully.")
else:
    st.error(
        "FastAPI is not running. Start the backend to use predictions."
    )

st.info(
    "Select a page from the navigation sidebar to get started."
)
