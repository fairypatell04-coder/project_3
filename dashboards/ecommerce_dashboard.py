import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="E-commerce Analytics", layout="wide")
st.title("🛒 E-commerce Analytics Dashboard")

# Load data
df = pd.read_csv(r"D:\PYTHON\TDA PROJECTS\DATA_ANALYSIS_PORTFOLIO\05_ecommerce_analysis\data\ecommerce_orders.csv")

# Sidebar filters
category = st.sidebar.multiselect("Select Category", df['Category'].unique(), default=df['Category'].unique())
payment = st.sidebar.multiselect("Select Payment Method", df['Payment_Method'].unique(), default=df['Payment_Method'].unique())

# Filter data
df_filtered = df[df['Category'].isin(category)]
df_filtered = df_filtered[df_filtered['Payment_Method'].isin(payment)]

# Sales by Category
sales_by_category = df_filtered.groupby('Category')['Final_Price(Rs.)'].sum().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(data=sales_by_category, x='Category', y='Final_Price(Rs.)', palette='viridis')
plt.title("Total Sales by Category")
st.pyplot(plt.gcf())
plt.close()

# Average Discount by Category
avg_discount = df_filtered.groupby('Category')['Discount (%)'].mean().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(data=avg_discount, x='Category', y='Discount (%)', palette='magma')
plt.title("Average Discount by Category")
st.pyplot(plt.gcf())
plt.close()

# Sales Trend Over Time
df_filtered['Purchase_Date'] = pd.to_datetime(df_filtered['Purchase_Date'], format='%d-%m-%Y')
sales_trend = df_filtered.groupby(df_filtered['Purchase_Date'].dt.to_period('M'))['Final_Price(Rs.)'].sum().reset_index()
sales_trend['Purchase_Date'] = sales_trend['Purchase_Date'].dt.to_timestamp()
plt.figure(figsize=(12,5))
sns.lineplot(data=sales_trend, x='Purchase_Date', y='Final_Price(Rs.)', marker='o')
plt.title("Sales Trend Over Time")
st.pyplot(plt.gcf())
plt.close()

# Key Insights
st.subheader("Key Insights")
st.markdown("""
- Sports and Clothing categories generate the highest revenue  
- Discounts impact sales; monitor high discount items  
- Net Banking is the most used payment method  
- Track monthly trends to plan promotions
""")
