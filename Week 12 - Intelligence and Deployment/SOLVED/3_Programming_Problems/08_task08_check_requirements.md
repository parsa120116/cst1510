# Week 12 – Task 8: Dependencies

`requirements.txt` (in this folder) lists every package the project needs.

Check it in a fresh virtual environment (Mac / Linux):

```
python3 -m venv fresh_env
source fresh_env/bin/activate
python -m pip install -r requirements.txt
python -c "import streamlit, pandas, bcrypt, requests, openai, dotenv; print('all packages import')"
deactivate
```

On Windows use `python -m venv fresh_env` and `fresh_env\Scripts\activate`.
