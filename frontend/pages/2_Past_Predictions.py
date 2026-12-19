
import streamlit as st
import pandas as pd

from utils.api import get_past_predictions

st.set_page_config(
    page_title="Past Predictions",
    page_icon="📊",
    layout="wide"
)

st.title("Past Predictions")

st.caption(
    "View previously generated house price and rent predictions."
)

if st.button("Refresh Data", type="primary"):
    st.rerun()

try:

    predictions = get_past_predictions(limit=100)

    if predictions:

        records = []

        for item in predictions:

            features = item.get("input_data") or {}

            prediction_type = features.get(
                "prediction_type",
                "Unknown"
            )

            records.append({
                "ID": item.get("id"),
                "Type": prediction_type,
                "Area (m²)": features.get("area"),
                "Bedrooms": features.get("bedrooms"),
                "Bathrooms": features.get("bathrooms"),
                "Prediction (€)": item.get("prediction"),
                "Created At": item.get("created_at")
            })

        df = pd.DataFrame(records)

        st.success(
            f"{len(df)} prediction records found."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Predictions",
                len(df)
            )

        with col2:
            st.metric(
                "House Price Predictions",
                int((df["Type"] == "sale").sum())
            )

        with col3:
            st.metric(
                "Rent Predictions",
                int((df["Type"] == "rent").sum())
            )

        st.divider()

        st.subheader("Prediction History")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No prediction history available yet."
        )

except Exception as error:

    st.error(str(error))
