import re

text = "Contact Ann on 07123 456789 or ann@mail.com. Bob: bob@work.org, 07987 654321."

# 1. the first phone number
phone = re.search(r"07\d{3} \d{6}", text)
print("First phone number:", phone.group())

# 2. every email address
emails = re.findall(r"[\w.]+@[\w.]+\.\w+", text)
print("Emails:", emails)

# 3. every digit replaced with *
masked = re.sub(r"\d", "*", text)
print("Masked:", masked)
