"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.

Exercise question: which continent has the highest death rate (deaths per 100 cases)?
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns, index=text_columns.index("continent") if "continent" in text_columns else 0)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))

# Exercise: answer the question at the top of the file
if {"continent", "cases", "deaths"}.issubset(df.columns):
    st.subheader("Deaths per 100 cases, by continent")
    totals = df.groupby("continent")[["cases", "deaths"]].sum()
    death_rate = (totals["deaths"] / totals["cases"] * 100).round(2).sort_values(ascending=False)
    st.bar_chart(death_rate)
    st.write(f"Highest death rate: **{death_rate.index[0]}** ({death_rate.iloc[0]} deaths per 100 cases)")
