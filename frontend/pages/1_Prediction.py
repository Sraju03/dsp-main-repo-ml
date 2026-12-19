
import streamlit as st

from utils.api import make_prediction

st.set_page_config(
    page_title="Property Prediction",
    page_icon="🏡",
    layout="wide"
)

st.title("Property Prediction")

st.caption(
    "Estimate the sale price or monthly rent of a property."
)

prediction_type = st.selectbox(
    "Prediction Type",
    [
        "House Price Prediction",
        "House Rent Prediction"
    ]
)

st.divider()

st.subheader("Property Details")

with st.form("property_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        area = st.number_input(
            "Area (m²)",
            min_value=10.0,
            value=75.0,
            step=5.0
        )

        bedrooms = st.number_input(
            "Bedrooms",
            min_value=0,
            max_value=20,
            value=2
        )

        bathrooms = st.number_input(
            "Bathrooms",
            min_value=1,
            max_value=10,
            value=1
        )

    with col2:
        property_age = st.number_input(
            "Property Age (years)",
            min_value=0,
            max_value=200,
            value=10
        )

        floor = st.number_input(
            "Floor",
            min_value=0,
            max_value=100,
            value=2
        )

        location_code = st.number_input(
            "Location Code",
            min_value=0,
            value=1
        )

    submitted = st.form_submit_button(
        "Generate Prediction",
        type="primary",
        use_container_width=True
    )


if submitted:

    features = {
        "prediction_type": (
            "sale"
            if prediction_type == "House Price Prediction"
            else "rent"
        ),
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "property_age": property_age,
        "floor": floor,
        "location_code": location_code
    }

    try:
        with st.spinner("Generating prediction..."):

            result = make_prediction(features)

        prediction = result.get("prediction")

        if prediction is not None:

            st.success("Prediction generated successfully!")

            st.divider()

            st.subheader("Prediction Result")

            unit = (
                "€"
                if prediction_type == "House Price Prediction"
                else "€/month"
            )

            st.metric(
                label=prediction_type,
                value=f"{unit} {float(prediction):,.2f}"
            )

            st.caption(
                f"Prediction ID: {result.get('id', 'N/A')}"
            )

        else:
            st.error("The API did not return a prediction value.")

    except Exception as error:
        st.error(str(error))
