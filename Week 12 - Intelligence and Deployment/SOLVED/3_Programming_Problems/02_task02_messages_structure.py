messages = [
    {"role": "system", "content": "You are a cybersecurity expert who explains threats simply to office staff."},
    {"role": "user", "content": "What is phishing and how do I spot a phishing email?"},
    {"role": "assistant", "content": "Phishing is a fake message that tries to trick you into giving away passwords or money. Look for urgent language, odd sender addresses and links that do not match the real website."},
    {"role": "user", "content": "What should I do if I already clicked the link?"},
]

print("Number of messages:", len(messages))
for message in messages:
    print(f"{message['role']:>9}: {message['content'][:60]}")

# Why the whole list is sent every time: the model has no memory between calls.
# Each call only sees the messages it is given, so to answer "What should I do if I already
# clicked the link?" it needs the earlier messages to know that "the link" means a phishing link.
