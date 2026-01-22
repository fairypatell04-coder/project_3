import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Business Sales Analysis", layout="wide")
st.title("📊 Business Sales Analysis Dashboard")

# Load data
df = pd.read_csv(r"D:\PYTHON\TDA PROJECTS\DATA_ANALYSIS_PORTFOLIO\01_business_sales_analysis\data\sales.csv")

# Sidebar filters
category = st.sidebar.multiselect("Select Category", df['Category'].unique(), default=df['Category'].unique())
region = st.sidebar.multiselect("Select Region", df['Region'].unique(), default=df['Region'].unique())

# Filtered data
df_filtered = df[df['Category'].isin(category)]
df_filtered = df_filtered[df_filtered['Region'].isin(region)]

# Sales by Category
sales_by_category = df_filtered.groupby('Category')['Sales'].sum().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(data=sales_by_category, x='Category', y='Sales', palette='viridis')
plt.title("Total Sales by Category")
st.pyplot(plt.gcf())
plt.close()

# Sales by Region
sales_by_region = df_filtered.groupby('Region')['Sales'].sum().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(data=sales_by_region, x='Region', y='Sales', palette='magma')
plt.title("Sales by Region")
st.pyplot(plt.gcf())
plt.close()

# Key insights
st.subheader("Key Insights")
st.markdown("""
- Technology products generate the highest revenue
- Focus marketing on high-performing regions
- Monitor discounts to optimize sales
""")
