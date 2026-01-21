import streamlit as st
import pandas as pd

df = pd.read_csv("../data/player_stats.csv")

st.title("Team Performance Dashboard")

team_points = df.groupby('Tm')['PTS'].sum()

st.bar_chart(team_points)
