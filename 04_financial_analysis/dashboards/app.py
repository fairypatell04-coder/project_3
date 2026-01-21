import streamlit as st
import pandas as pd

# Load news dataset
df = pd.read_csv("../data/news.csv")

# Title
st.title("News Analytics Dashboard")

# Preview data
st.subheader("News Dataset Preview")
st.dataframe(df.head())

# Count of news articles by category (Sales equivalent)
st.subheader("Number of News Articles by Category")
category_count = df['category'].value_counts()
st.bar_chart(category_count)
