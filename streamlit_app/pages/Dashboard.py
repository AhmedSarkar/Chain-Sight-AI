import streamlit as st

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "predictions"
    / "inventory_recommendations.csv"
)

df = pd.read_csv(DATA_PATH)


st.title("Dashboard")

col1,col2,col3=st.columns(3)

col1.metric("Products",df["product_id"].nunique())

col2.metric("Warehouses",df["warehouse_id"].nunique())

col3.metric("Average Demand",round(df["predicted_demand"].mean(),2))

st.dataframe(df.head())