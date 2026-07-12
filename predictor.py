import streamlit as st
import pandas as pd
import joblib

# Load saved files
model = joblib.load("models/best_model.pkl")
encoder = joblib.load("models/encoder.pkl")
scaler = joblib.load("models/scaler.pkl")


def show_predictor():

    st.header("🏠 House Price Prediction")

    st.write("Enter the house details below:")

    house_id = st.number_input("House ID", min_value=1, value=1)

    area = st.number_input("Area (sqft)", min_value=500, max_value=5000, value=1500)

    bedrooms = st.slider("Bedrooms", 1, 6, 3)

    bathrooms = st.slider("Bathrooms", 1, 5, 2)

    floors = st.slider("Floors", 1, 3, 1)

    parking = st.slider("Parking", 0, 3, 1)

    age = st.slider("House Age", 0, 40, 5)

    location = st.selectbox(
        "Location",
        ["Downtown", "Metro", "Rural", "Suburban", "Urban"]
    )

    furnishing = st.selectbox(
        "Furnishing",
        ["Furnished", "Semi-Furnished", "Unfurnished"]
    )

    if st.button("Predict House Price"):

        # Create input dataframe
        input_df = pd.DataFrame({
            "House_ID": [house_id],
            "Area_sqft": [area],
            "Bedrooms": [bedrooms],
            "Bathrooms": [bathrooms],
            "Floors": [floors],
            "Parking": [parking],
            "House_Age": [age],
            "Location": [location],
            "Furnishing": [furnishing]
        })

        # Encode categorical columns
        input_df[["Location", "Furnishing"]] = encoder.transform(
            input_df[["Location", "Furnishing"]]
        )

        # Scale data
        input_scaled = scaler.transform(input_df)

        # Prediction
        prediction = model.predict(input_scaled)

        st.success(f"🏡 Estimated House Price: ₹ {prediction[0]:,.0f}")