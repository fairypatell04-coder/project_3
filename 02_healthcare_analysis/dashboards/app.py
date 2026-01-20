import streamlit as st
import pandas as pd

df = pd.read_csv("../data/patient_data.csv")

st.title("Insurance Charges Dashboard")

st.bar_chart(df['charges'])