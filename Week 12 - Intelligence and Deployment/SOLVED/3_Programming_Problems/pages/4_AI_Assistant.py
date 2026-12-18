# Task 6: Streamlit chat page.  Needs .streamlit/secrets.toml with OPENAI_API_KEY = "sk-..."
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI Assistant", layout="wide")

# authentication guard
if not st.session_state.get("logged_in", False):
    st.warning("Please log in first.")
    st.switch_page("Home.py")
    st.stop()

PROMPTS = {
    "Cybersecurity": "You are a senior incident response analyst. Give clear, practical security advice with bullet points.",
    "Data Science": "You are an experienced data scientist. Explain methods simply and give Python examples when useful.",
    "IT Operations": "You are an IT operations lead. Give the likely cause, the checks to run and the fix, step by step.",
}

try:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
except Exception:
    st.error('No OPENAI_API_KEY in .streamlit/secrets.toml. Add the line  OPENAI_API_KEY = "sk-..."  and restart.')
    st.stop()

if "ai_messages" not in st.session_state:
    st.session_state["ai_messages"] = []

with st.sidebar:
    st.title("AI Assistant")
    domain = st.selectbox("Domain", list(PROMPTS))
    st.write("Messages:", len(st.session_state["ai_messages"]))
    if st.button("Clear Chat"):
        st.session_state["ai_messages"] = []
        st.rerun()

st.title(f"AI Assistant: {domain}")

for message in st.session_state["ai_messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a question")
if question:
    st.session_state["ai_messages"].append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        reply = ""
        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": PROMPTS[domain]}] + st.session_state["ai_messages"],
            stream=True,
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                reply += chunk.choices[0].delta.content
                placeholder.markdown(reply + "▌")
        placeholder.markdown(reply)

    st.session_state["ai_messages"].append({"role": "assistant", "content": reply})
