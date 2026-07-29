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

st.title("Analytics")

st.bar_chart(
    df.groupby("country")["predicted_demand"].mean()
)

st.line_chart(
    df.groupby("order_month")["predicted_demand"].mean()
)