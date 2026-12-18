import os

from dotenv import load_dotenv
from openai import OpenAI

CYBER_PROMPT = """You are a senior incident response analyst in a security operations centre.
Answer with clear headings and bullet points. If information is missing, say so instead of guessing."""

incident = {
    "id": 42,
    "severity": "High",
    "category": "Phishing",
    "status": "Open",
    "description": "Five staff in Finance received an email pretending to be from the CEO asking them to log in to a fake payroll page. Two entered their passwords.",
}


def build_incident_prompt(incident):
    return f"""Analyse this security incident.

Incident ID: {incident['id']}
Severity: {incident['severity']}
Category: {incident['category']}
Status: {incident['status']}
Description: {incident['description']}

Please give:
1. Root cause analysis
2. Immediate containment actions (bullet points)
3. Long-term prevention measures
4. Risk assessment: Low, Medium, High or Critical, with a reason"""


prompt = build_incident_prompt(incident)
print(prompt)

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("\nNo OPENAI_API_KEY found in .env, so the prompt was not sent.")
else:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": CYBER_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    print("\n" + response.choices[0].message.content)
