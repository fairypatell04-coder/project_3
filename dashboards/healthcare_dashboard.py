# dashboards/healthcare_dashboard.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Healthcare Data Analysis", layout="wide")
st.title("🏥 Healthcare Data Analysis Dashboard")

# Load data
df = pd.read_csv(r"D:\PYTHON\TDA PROJECTS\DATA_ANALYSIS_PORTFOLIO\02_healthcare_analysis\data\patient_data.csv")

# Sidebar filters
age_range = st.sidebar.slider("Select Age Range", int(df['age'].min()), int(df['age'].max()), (0, 100))
sex_filter = st.sidebar.multiselect("Select Sex", df['sex'].unique(), default=df['sex'].unique())
smoker_filter = st.sidebar.multiselect("Select Smoker Status", df['smoker'].unique(), default=df['smoker'].unique())
region_filter = st.sidebar.multiselect("Select Region", df['region'].unique(), default=df['region'].unique())

# Filter data
df_filtered = df[
    (df['age'] >= age_range[0]) & (df['age'] <= age_range[1]) &
    (df['sex'].isin(sex_filter)) &
    (df['smoker'].isin(smoker_filter)) &
    (df['region'].isin(region_filter))
]

# 1️⃣ Age Distribution
plt.figure(figsize=(10,5))
sns.histplot(df_filtered['age'], bins=20, kde=True, color='skyblue')
plt.title("Patient Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")
st.pyplot(plt.gcf())
plt.close()

# 2️⃣ BMI Distribution
plt.figure(figsize=(10,5))
sns.histplot(df_filtered['bmi'], bins=20, kde=True, color='lightgreen')
plt.title("Patient BMI Distribution")
plt.xlabel("BMI")
plt.ylabel("Number of Patients")
st.pyplot(plt.gcf())
plt.close()

# 3️⃣ Charges vs Smoker
plt.figure(figsize=(10,5))
sns.boxplot(data=df_filtered, x='smoker', y='charges', palette='magma')
plt.title("Charges by Smoker Status")
st.pyplot(plt.gcf())
plt.close()

# 4️⃣ Charges by Region
region_charges = df_filtered.groupby('region')['charges'].mean().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(data=region_charges, x='region', y='charges', palette='viridis')
plt.title("Average Charges by Region")
st.pyplot(plt.gcf())
plt.close()

# Key Insights
st.subheader("Key Insights")
st.markdown("""
- Age and BMI distributions show the majority of patients are young adults.  
- Smokers incur higher medical charges on average.  
- Certain regions like [replace with highest from data] have higher average charges.  
- Insights can help in risk assessment and insurance planning.
""")
