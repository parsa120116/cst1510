conversation = [
    {"role": "system", "content": "You are a helpful data assistant."},
    {"role": "user", "content": "How many rows are there?"},
    {"role": "assistant", "content": "There are 500 rows."},
    {"role": "user", "content": "And how many columns?"},
]
for message in conversation:
    print(f'{message["role"]:>9}: {message["content"]}')
