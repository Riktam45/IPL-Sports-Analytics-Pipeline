import streamlit as st
import pandas as pd

st.title("IPL Sports Analytics Dashboard")

matches = pd.read_csv("../data/matches.csv")

st.subheader("Matches Dataset")

st.write(matches.head())

team_wins = matches['winner'].value_counts()

st.bar_chart(team_wins)