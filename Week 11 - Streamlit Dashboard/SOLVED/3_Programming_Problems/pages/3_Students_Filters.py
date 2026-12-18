# Task 6: interactive filters
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student filters", layout="wide")
st.title("Students: filters")

students = pd.read_csv("DATA/students.csv")

city = st.sidebar.selectbox("City", ["All"] + sorted(students["City"].unique()))
min_grade = st.sidebar.slider("Minimum grade", 0, 100, 0)

filtered = students[students["Grade"] >= min_grade]
if city != "All":
    filtered = filtered[filtered["City"] == city]

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(filtered))
c2.metric("Average grade", round(filtered["Grade"].mean(), 1) if len(filtered) else 0)
c3.metric("Average attendance", f"{filtered['Attendance'].mean():.1f}%" if len(filtered) else "-")

st.dataframe(filtered)
