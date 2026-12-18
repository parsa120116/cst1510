import os

from dotenv import load_dotenv
from openai import OpenAI


def run_console_chat(system_prompt, client):
    messages = [{"role": "system", "content": system_prompt}]
    while True:
        user_text = input("You: ")
        if user_text.strip().lower() == "quit":
            print("Goodbye!")
            break
        messages.append({"role": "user", "content": user_text})
        response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
        reply = response.choices[0].message.content
        print("Assistant:", reply)
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("No OPENAI_API_KEY found in .env, so the chat cannot start.")
    else:
        run_console_chat("You are a helpful assistant. Keep answers short.", OpenAI(api_key=api_key))
