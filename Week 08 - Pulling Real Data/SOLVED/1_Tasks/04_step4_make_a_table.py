import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None

data = requests.get(URL, params=PARAMS, timeout=15).json()
records = data[RECORDS_KEY] if RECORDS_KEY else data
table = pd.json_normalize(records, sep="_")
print(table.shape, "(rows, columns)")
print(list(table.columns))
print(table.head())
