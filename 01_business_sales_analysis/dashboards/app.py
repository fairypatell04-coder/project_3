import streamlit as st
import pandas as pd

df = pd.read_csv("C:/Users/Fairy/Downloads/archive/train.csv")

st.title("Sales Dashboard")

st.bar_chart(df['Sales'])