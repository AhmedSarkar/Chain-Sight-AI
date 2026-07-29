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

st.title("Inventory Recommendation")

st.dataframe(df[
    [
        "product_id",
        "stock_quantity",
        "predicted_demand",
        "recommendation"
    ]
])

st.bar_chart(df["recommendation"].value_counts())