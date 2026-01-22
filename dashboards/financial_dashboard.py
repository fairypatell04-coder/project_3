# dashboards/financial_dashboard.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(page_title="Financial Market Analysis", layout="wide")
st.title("📈 Financial Market News Dashboard")

# --- Load Data ---
# Make sure this path points to your CSV
df = pd.read_csv(r"D:\PYTHON\TDA PROJECTS\DATA_ANALYSIS_PORTFOLIO\04_financial_analysis\data\financials.csv")

# Convert UNIX timestamp to datetime
df['datetime'] = pd.to_datetime(df['datetime'], unit='s')

# --- Sidebar Filters ---
ticker_filter = st.sidebar.multiselect(
    "Select Stock",
    df['related'].unique(),
    default=df['related'].unique()
)

source_filter = st.sidebar.multiselect(
    "Select Source",
    df['source'].unique(),
    default=df['source'].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    df['category'].unique(),
    default=df['category'].unique()
)

# Filter data
df_filtered = df[
    (df['related'].isin(ticker_filter)) &
    (df['source'].isin(source_filter)) &
    (df['category'].isin(category_filter))
]

# --- Visualizations ---

# 1️⃣ Monthly News Count
news_trend = df_filtered.groupby(df_filtered['datetime'].dt.to_period('M')).size().reset_index(name='Count')
news_trend['datetime'] = news_trend['datetime'].dt.to_timestamp()

plt.figure(figsize=(12,5))
sns.lineplot(data=news_trend, x='datetime', y='Count', marker='o')
plt.title("Monthly News Count by Selected Stocks")
plt.xlabel("Month")
plt.ylabel("Number of News Articles")
st.pyplot(plt.gcf())
plt.close()

# 2️⃣ News Count by Source
source_count = df_filtered['source'].value_counts().reset_index()
source_count.columns = ['Source', 'Count']

plt.figure(figsize=(8,5))
sns.barplot(data=source_count, x='Source', y='Count', palette='magma')
plt.title("News Count by Source")
st.pyplot(plt.gcf())
plt.close()

# 3️⃣ News Count by Category
category_count = df_filtered['category'].value_counts().reset_index()
category_count.columns = ['Category', 'Count']

plt.figure(figsize=(8,5))
sns.barplot(data=category_count, x='Category', y='Count', palette='viridis')
plt.title("News Count by Category")
st.pyplot(plt.gcf())
plt.close()

# 4️⃣ Recent Headlines Table
st.subheader("📋 Recent News Headlines")
st.dataframe(
    df_filtered[['datetime', 'headline', 'related', 'source', 'url']]
    .sort_values('datetime', ascending=False)
    .reset_index(drop=True)
)

# --- Key Insights ---
st.subheader("Key Insights")
st.markdown("""
- Tech stocks like GOOGL receive the most news coverage.  
- Yahoo is the dominant source of market news.  
- Category trends can reveal market sentiment (e.g., company vs sector news).  
- Monthly news spikes often align with earnings reports or major market events.
""")
