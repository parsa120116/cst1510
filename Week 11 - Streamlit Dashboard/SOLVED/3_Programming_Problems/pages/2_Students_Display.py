# Task 5: display data
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Students", layout="wide")
st.title("Students")

students = pd.read_csv("DATA/students.csv")

st.dataframe(students)

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(students))
c2.metric("Average grade", round(students["Grade"].mean(), 1))
c3.metric("Average attendance", f"{students['Attendance'].mean():.1f}%")
