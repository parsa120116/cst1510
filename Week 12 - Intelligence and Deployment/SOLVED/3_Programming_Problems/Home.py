# Login page from Week 11 Task 3, so the AI page can be tried.  Run:  streamlit run Home.py
import streamlit as st

st.set_page_config(page_title="Login", layout="centered")

# test users only, never do this with real passwords
TEST_USERS = {
    "alice": {"password": "alice123", "role": "admin"},
    "bob": {"password": "bob123", "role": "user"},
}

for key, default in [("logged_in", False), ("username", None), ("role", None)]:
    if key not in st.session_state:
        st.session_state[key] = default

if st.session_state["logged_in"]:
    st.switch_page("pages/4_AI_Assistant.py")

st.title("Log in")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Log in")

if submitted:
    user = TEST_USERS.get(username)
    if user is not None and user["password"] == password:
        st.session_state["logged_in"] = True
        st.session_state["username"] = username
        st.session_state["role"] = user["role"]
        st.switch_page("pages/4_AI_Assistant.py")
    else:
        st.error("Invalid credentials")
