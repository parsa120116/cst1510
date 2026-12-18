import getpass
import os

from openai import OpenAI, OpenAIError

api_key = os.environ.get("AI_API_KEY", "")
if not api_key:
    try:
        api_key = getpass.getpass("Paste your key (not saved, press Enter to skip): ")
    except Exception:
        api_key = ""

MODEL = "llama-3.3-70b-versatile"          # for OpenAI use "gpt-4o-mini"

if api_key:
    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    for system_message in ["You answer in one short sentence.", "You are a pirate."]:      # Exercise: the pirate
        try:
            reply = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "Why is hashing better than encrypting for passwords?"},
                ],
            )
            print(f"[{system_message}]")
            print(reply.choices[0].message.content)
        except OpenAIError as error:
            print("The AI service said:", error)
else:
    print("No key: skipping the call. You can still do every other step.")
