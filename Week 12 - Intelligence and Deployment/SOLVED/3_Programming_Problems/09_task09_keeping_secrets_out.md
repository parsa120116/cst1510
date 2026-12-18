# Week 12 – Task 9: Keeping secrets out of the repository

1. The real key lives only in `.streamlit/secrets.toml` (for Streamlit) and `.env` (for the console scripts). Both are made by copying `secrets.toml.example` / `.env.example` and pasting the real key in.
2. `.gitignore` (in this folder) lists `.env`, `.streamlit/secrets.toml`, every `.db` file and `DATA/users.txt`.
3. Check before every commit:

```
git add .
git status
git check-ignore -v .env .streamlit/secrets.toml
```

`git status` must not list `.env`, `secrets.toml` or any `.db` file, and `git check-ignore` should print the `.gitignore` line that ignores each one.
If a key was ever pushed by mistake, delete that key on the provider's website and make a new one: removing the file later does not remove it from the Git history.
