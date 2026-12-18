# Checks that Git ignores .streamlit/secrets.toml (run it inside your CST1510_CW2 git repository).
import subprocess
from pathlib import Path

project = Path(__file__).parent / "CST1510_CW2"
result = subprocess.run(["git", "check-ignore", "-v", ".streamlit/secrets.toml"], cwd=project, capture_output=True, text=True)
if result.returncode == 128:
    print("This folder is not a Git repository yet: run  git init  (or clone your CST1510_CW2 repo) first.")
else:
    print(result.stdout.strip() or "NOT ignored: add  .streamlit/secrets.toml  to your .gitignore BEFORE you commit")
