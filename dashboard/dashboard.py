import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Supply Chain Dashboard", layout="wide")

st.title("Supply Chain Logistics AI Dashboard")

df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Delivery_Time": [32, 28, 30, 26, 24],
    "Fuel_Cost": [1200, 1300, 1250, 1400, 1500],
})

col1, col2 = st.columns(2)

with col1:
    fig = px.line(df, x="Month", y="Delivery_Time", title="Delivery Performance")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig2 = px.bar(df, x="Month", y="Fuel_Cost", title="Fuel Cost Analytics")
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Inventory Overview")

inventory = pd.DataFrame({
    "Item": ["Rice", "Oil", "Sugar", "Wheat"],
    "Stock": [500, 300, 250, 600]
})

st.dataframe(inventory, use_container_width=True)