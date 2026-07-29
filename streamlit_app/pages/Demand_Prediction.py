import streamlit as st
import requests

st.title("Demand Prediction")

product_id=st.number_input("Product ID",1)
warehouse_id=st.number_input("Warehouse ID",1)
stock_quantity=st.number_input("Stock Quantity",1)
reorder_level=st.number_input("Reorder Level",1)
price=st.number_input("Price",1.0)

if st.button("Predict"):

    payload={
        "product_id":product_id,
        "warehouse_id":warehouse_id,
        "order_status":"Pending",
        "stock_quantity":stock_quantity,
        "reorder_level":reorder_level,
        "category":1,
        "price":price,
        "city":"Tokyo",
        "country":"Japan",
        "carrier":1,
        "shipment_status":1,
        "order_year":2026,
        "order_month":7,
        "order_day":29,
        "order_dayofweek":2,
        "delivery_days":-1,
        "low_stock":0
    }

    result=requests.post(
        "http://127.0.0.1:8000/prediction/predict-demand",
        json=payload
    )

    st.json(result.json())