import json

text = '{"name": "Rex", "age": 4, "vaccinated": true, "tags": ["dog", "friendly"]}'
pet = json.loads(text)
print(type(pet), pet["name"], pet["vaccinated"], pet["tags"][0])
