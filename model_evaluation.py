import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

def show_model_evaluation(df):

    st.header("📈 Model Evaluation")

    # Load Model
    model = joblib.load("models/best_model.pkl")
    encoder = joblib.load("models/encoder.pkl")
    scaler = joblib.load("models/scaler.pkl")

    # Encode categorical columns
    data = df.copy()
    data[["Location", "Furnishing"]] = encoder.transform(
        data[["Location", "Furnishing"]]
    )

    # Features & Target
    X = data.drop("Price", axis=1)
    y = data["Price"]

    # Scale
    X_scaled = scaler.transform(X)

    # Prediction
    y_pred = model.predict(X_scaled)

    # Metrics
    mae = mean_absolute_error(y, y_pred)
    mse = mean_squared_error(y, y_pred)
    rmse = mse ** 0.5
    r2 = r2_score(y, y_pred)

    st.subheader("Performance Metrics")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("MAE", f"{mae:,.0f}")

    with c2:
        st.metric("RMSE", f"{rmse:,.0f}")

    st.metric("R² Score", f"{r2:.4f}")

    st.subheader("Actual vs Predicted")

    fig, ax = plt.subplots(figsize=(7,5))

    ax.scatter(y, y_pred)

    ax.set_xlabel("Actual Price")
    ax.set_ylabel("Predicted Price")
    ax.set_title("Actual vs Predicted House Price")

    st.pyplot(fig)