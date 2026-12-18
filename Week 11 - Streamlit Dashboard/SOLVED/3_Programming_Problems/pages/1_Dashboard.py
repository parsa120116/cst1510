# Task 4: protected dashboard page
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dashboard", layout="wide")

# authentication guard
if not st.session_state.get("logged_in", False):
    st.warning("Please log in first.")
    st.switch_page("Home.py")
    st.stop()

st.title("Incidents dashboard")
st.write(f"Welcome **{st.session_state['username']}** (role: {st.session_state['role']})")

incidents = pd.DataFrame({
    "severity": ["Critical", "High", "Low", "Medium", "Critical", "High", "Low", "Medium"],
    "category": ["Ransomware", "Phishing", "Policy", "Malware", "Phishing", "Malware", "Phishing", "Policy"],
    "status": ["Open", "Closed", "Open", "In Progress", "Open", "Closed", "Closed", "Open"],
})

col1, col2, col3 = st.columns(3)
col1.metric("Total incidents", len(incidents))
col2.metric("Open", (incidents["status"] == "Open").sum())
col3.metric("Critical", (incidents["severity"] == "Critical").sum())

st.subheader("Incidents per category")
st.bar_chart(incidents["category"].value_counts())

st.subheader("All incidents")
st.dataframe(incidents)

if st.sidebar.button("Logout"):
    for key in ["logged_in", "username", "role"]:
        st.session_state[key] = False if key == "logged_in" else None
    st.switch_page("Home.py")
