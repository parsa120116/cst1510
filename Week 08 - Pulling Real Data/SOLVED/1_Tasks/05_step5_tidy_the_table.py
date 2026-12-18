import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None

RENAME = {}
KEEP = ["country", "continent", "cases", "deaths", "recovered", "tests", "population", "active"]
MUST_HAVE = ["cases", "continent"]

data = requests.get(URL, params=PARAMS, timeout=15).json()
records = data[RECORDS_KEY] if RECORDS_KEY else data
table = pd.json_normalize(records, sep="_")

tidy = table.rename(columns=RENAME)
tidy = tidy[KEEP]
tidy = tidy.dropna(subset=MUST_HAVE)
print(tidy.shape)
print(tidy.head())
