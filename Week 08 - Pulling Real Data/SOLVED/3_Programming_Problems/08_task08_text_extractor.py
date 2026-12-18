import re

log_data = 'User 192.168.1.1 logged in. Failed login from 10.0.0.55. Connection closed by 192.168.1.1.'

ips = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", log_data)

# keep only real IPs: every part must be 0-255
valid_ips = [ip for ip in ips if all(0 <= int(part) <= 255 for part in ip.split("."))]

print("All IPs found:", valid_ips)
print("Unique IPs:", set(valid_ips))
print("Number of unique IPs:", len(set(valid_ips)))
