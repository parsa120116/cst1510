# Run:  streamlit run 01_task01_demo.py
import streamlit as st

st.set_page_config(page_title="Widgets demo", layout="wide")

st.title("Streamlit widgets demo")
st.subheader("Core widgets")
st.write("Every widget below re-runs the whole script when you change it.")

name = st.text_input("Your name")
age = st.number_input("Your age", min_value=0, max_value=120, value=18)
course = st.selectbox("Your course", ["Computer Science", "Data Science", "Cyber Security", "Mathematics"])

if st.button("Submit"):
    st.success(f"Thanks {name or 'student'}! Age {age}, course: {course}.")

col1, col2, col3 = st.columns(3)
col1.metric("Students", 25)
col2.metric("Average grade", 76.2, "+1.5")
col3.metric("Attendance", "82%", "-2%")

st.sidebar.title("Sidebar")
st.sidebar.write("Menus, filters and settings usually go here.")
