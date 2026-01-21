import streamlit as st
import pandas as pd

df = pd.read_csv("../data/ecommerce_data.csv")

st.title("Sales Dashboard")

# Category-wise total sales
category_sales = df.groupby('Category')['Final_Price(Rs.)'].sum()

st.bar_chart(category_sales)
