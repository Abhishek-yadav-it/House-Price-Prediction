import streamlit as st
import pandas as pd

# Import Pages
from dashboard import show_dashboard
from explorer import show_explorer
from analytics import show_analytics
from predictor import show_predictor
from model_evaluation import show_model_evaluation
from project_info import show_project_info

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_excel("Dataset/House_Price_Dataset_2500_Rows.xlsx")

# -----------------------------
# Title
# -----------------------------
st.title("🏠 Smart House Price Prediction System")
st.write("Welcome to our Machine Learning Project.")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🏠 Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Dataset Explorer",
        "Analytics",
        "Model Evaluation",
        "Price Estimator",
        "Project Information"
    ]
)

# -----------------------------
# Navigation
# -----------------------------
if page == "Dashboard":
    show_dashboard(df)

elif page == "Dataset Explorer":
    show_explorer(df)

elif page == "Analytics":
    show_analytics(df)

elif page == "Model Evaluation":
    show_model_evaluation(df)

elif page == "Price Estimator":
    show_predictor()

elif page == "Project Information":
    show_project_info()