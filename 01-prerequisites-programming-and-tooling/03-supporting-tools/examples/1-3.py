import json
record = {"van": "A", "parcels": 2}
text = json.dumps(record, sort_keys=True)
loaded = json.loads(text)
print(text)
print(loaded["parcels"])
