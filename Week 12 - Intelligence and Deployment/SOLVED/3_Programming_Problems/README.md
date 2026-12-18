# Week 12 Programming Problems – AI Assistant

A Streamlit app with a login page and an AI assistant page for three areas: cybersecurity, data science and IT operations. The `0N_task0N_*.py` files are the console versions of each step.

## Install

```
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Set up the secrets

```
cp .env.example .env
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Paste your OpenAI key into both files. They are in `.gitignore`, so they are never uploaded.

## Run

```
python 01_task01_first_api_call.py      # one question in the terminal
python 03_task03_multi_turn_console_chat.py
streamlit run Home.py                   # the web app (test users: alice / alice123, bob / bob123)
```
