import streamlit as st

def show_dashboard(df):

    st.header("🏠 Dashboard")

    st.write("Welcome to the Smart House Price Prediction Dashboard.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Dataset Rows", len(df))

    with col2:
        st.metric("Features", len(df.columns) - 1)

    with col3:
        st.metric("Best Model", "Random Forest")