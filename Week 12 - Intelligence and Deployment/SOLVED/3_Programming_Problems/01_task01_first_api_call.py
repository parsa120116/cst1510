# Needs a .env file next to this script with:  OPENAI_API_KEY=sk-...
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("No OPENAI_API_KEY found in .env, so the call was skipped.")
else:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "In one sentence, what is SQL injection?"},
        ],
    )
    print(response.choices[0].message.content)
    print("Total tokens used:", response.usage.total_tokens)
