# Run:  streamlit run practice/02_step2_practice_state.py
import streamlit as st

if "clicks" not in st.session_state:
    st.session_state["clicks"] = 0

if st.button("Click me"):
    st.session_state["clicks"] += 1
st.write("Clicks so far:", st.session_state["clicks"])

with st.form("hello_form"):
    word = st.text_input("Say a word")
    sent = st.form_submit_button("Send")
if sent:
    st.success(f"You said: {word}")

# Exercise answer: after 3 clicks the count is 3. After refreshing the page (F5) it goes back to 0,
# because refreshing starts a new browser session, and session_state belongs to one session only.
