# Task 8: caching
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Students (cached)", layout="wide")
st.title("Students: cached loading")


# Streamlit re-runs this whole file every time a widget changes. Without the cache the CSV
# would be read from disk on every rerun. @st.cache_data keeps the result of the first call
# in memory, so later reruns get the table straight away instead of loading the file again.
@st.cache_data
def load_students(path):
    return pd.read_csv(path)


students = load_students("DATA/students.csv")

city = st.sidebar.selectbox("City", ["All"] + sorted(students["City"].unique()))
min_grade = st.sidebar.slider("Minimum grade", 0, 100, 0)

filtered = students[students["Grade"] >= min_grade]
if city != "All":
    filtered = filtered[filtered["City"] == city]

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(filtered))
c2.metric("Average grade", round(filtered["Grade"].mean(), 1) if len(filtered) else 0)
c3.metric("Average attendance", f"{filtered['Attendance'].mean():.1f}%" if len(filtered) else "-")

table_tab, charts_tab = st.tabs(["Table", "Charts"])
with table_tab:
    st.dataframe(filtered)
with charts_tab:
    st.bar_chart(filtered.groupby("Course")["Grade"].mean())
