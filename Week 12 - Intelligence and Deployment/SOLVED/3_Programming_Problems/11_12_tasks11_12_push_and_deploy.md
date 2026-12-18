# Week 12 – Tasks 11 and 12: push to GitHub and deploy

These two need your own GitHub and Streamlit accounts, so you do them yourself.

## Task 11: push to GitHub

1. On github.com: **New repository**, give it a name, leave it empty (no README).
2. In the VS Code terminal, inside the project folder:

```
git init
git add .
git status                      # check: no .env, secrets.toml or .db files
git commit -m "AI assistant app with login"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

3. Open the repository on GitHub and check that no password, key or database file is there.

## Task 12: deploy to Streamlit Community Cloud

1. Go to share.streamlit.io and sign in with GitHub.
2. **Create app** → choose the repository, branch `main`, main file `Home.py` → **Deploy**.
3. In the app's **Settings → Secrets**, paste:

```
OPENAI_API_KEY = "sk-your-real-key"
```

4. Open the public URL and test: log in as `alice`, open the AI Assistant page, ask a question, and check that opening the page without logging in sends you back to the login page.
5. That URL is what you submit.
