# dashboards/sports_dashboard.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Sports Analytics", layout="wide")
st.title("🏟 Sports Analytics Dashboard")

# Load data
df = pd.read_csv(r"D:\PYTHON\TDA PROJECTS\DATA_ANALYSIS_PORTFOLIO\03_sports_analytics\data\player_stats.csv")

# Convert Data column to datetime
df['Data'] = pd.to_datetime(df['Data'], dayfirst=True)

# Sidebar filters
team_filter = st.sidebar.multiselect("Select Team", df['Tm'].unique(), default=df['Tm'].unique())
opponent_filter = st.sidebar.multiselect("Select Opponent", df['Opp'].unique(), default=df['Opp'].unique())
date_range = st.sidebar.date_input("Select Date Range", [df['Data'].min(), df['Data'].max()])

# Filter data
df_filtered = df[
    (df['Tm'].isin(team_filter)) &
    (df['Opp'].isin(opponent_filter)) &
    (df['Data'] >= pd.to_datetime(date_range[0])) &
    (df['Data'] <= pd.to_datetime(date_range[1]))
]

# 1️⃣ Average Player Points
player_points = df_filtered.groupby('Player')['PTS'].mean().reset_index()
plt.figure(figsize=(10,5))
sns.barplot(data=player_points.sort_values('PTS', ascending=False).head(10), x='Player', y='PTS', palette='coolwarm')
plt.xticks(rotation=45)
plt.title("Top 10 Players by Average Points")
st.pyplot(plt.gcf())
plt.close()

# 2️⃣ Team Win Rate
df_filtered['Win'] = df_filtered['Res'].apply(lambda x: 1 if x=='W' else 0)
team_win = df_filtered.groupby('Tm')['Win'].mean().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(data=team_win, x='Tm', y='Win', palette='cividis')
plt.title("Team Win Rate")
st.pyplot(plt.gcf())
plt.close()

# 3️⃣ Average Assists by Player
player_assists = df_filtered.groupby('Player')['AST'].mean().reset_index()
plt.figure(figsize=(10,5))
sns.barplot(data=player_assists.sort_values('AST', ascending=False).head(10), x='Player', y='AST', palette='viridis')
plt.xticks(rotation=45)
plt.title("Top 10 Players by Average Assists")
st.pyplot(plt.gcf())
plt.close()

# Key Insights
st.subheader("Key Insights")
st.markdown("""
- Top scorers significantly impact team wins.  
- Teams with balanced assists distribution perform better.  
- Player performance varies by opponent and match date.  
""")
