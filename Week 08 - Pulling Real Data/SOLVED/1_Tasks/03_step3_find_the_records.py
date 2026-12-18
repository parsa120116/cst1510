import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}

response = requests.get(URL, params=PARAMS, timeout=15)
data = response.json()
print("Type:", type(data))
if isinstance(data, dict):
    print("Keys:", list(data.keys()))
else:
    print("It is already a list of", len(data), "records")

# COVID-19 comes back as a list, so RECORDS_KEY = None
