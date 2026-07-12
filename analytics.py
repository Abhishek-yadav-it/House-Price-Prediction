import streamlit as st
import matplotlib.pyplot as plt

def show_analytics(df):

    st.header("📈 Data Analytics")

    # Chart 1
    st.subheader("1. House Price Distribution")

    fig, ax = plt.subplots(figsize=(8,5))
    ax.hist(df["Price"], bins=30, edgecolor="black")
    ax.set_title("House Price Distribution")
    ax.set_xlabel("Price")
    ax.set_ylabel("Count")
    st.pyplot(fig)

    # Chart 2
    st.subheader("2. Area Distribution")

    fig, ax = plt.subplots(figsize=(8,5))
    ax.hist(df["Area_sqft"], bins=30, edgecolor="black")
    ax.set_title("Area Distribution")
    ax.set_xlabel("Area (sqft)")
    ax.set_ylabel("Count")
    st.pyplot(fig)

    # Chart 3
    st.subheader("3. Average Price by Location")

    fig, ax = plt.subplots(figsize=(8,5))
    df.groupby("Location")["Price"].mean().plot(kind="bar", ax=ax)
    ax.set_title("Average Price by Location")
    ax.set_xlabel("Location")
    ax.set_ylabel("Average Price")
    st.pyplot(fig)

    # Chart 4
    st.subheader("4. Bedroom Distribution")

    fig, ax = plt.subplots(figsize=(8,5))
    df["Bedrooms"].value_counts().sort_index().plot(kind="bar", ax=ax)
    ax.set_title("Bedroom Distribution")
    ax.set_xlabel("Bedrooms")
    ax.set_ylabel("Count")
    st.pyplot(fig)

    # Chart 5
    st.subheader("5. Parking vs Average Price")

    fig, ax = plt.subplots(figsize=(8,5))
    df.groupby("Parking")["Price"].mean().plot(kind="bar", ax=ax)
    ax.set_title("Parking vs Average Price")
    ax.set_xlabel("Parking")
    ax.set_ylabel("Average Price")
    st.pyplot(fig)