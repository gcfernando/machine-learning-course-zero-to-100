import csv
import json
from pathlib import Path
import tempfile
def mock_api(text):
    rows = json.loads(text)
    if not isinstance(rows, list):
        raise ValueError("JSON root must be a list")
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("every row must be an object")
        if set(row) != {"id", "parcels"} or not isinstance(row["id"], str) or not row["id"]:
            raise ValueError("invalid row schema")
        if type(row["parcels"]) is not int or row["parcels"] < 0:
            raise ValueError("count must be a nonnegative integer")
        if row["id"] in seen:
            raise ValueError("duplicate ID")
        seen.add(row["id"])
    return json.dumps(rows)
original = [{"id": "001", "parcels": 2}, {"id": "002", "parcels": 5}]
with tempfile.TemporaryDirectory() as work:
    path = Path(work) / "orders.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["id", "parcels"])
        writer.writeheader()
        writer.writerows(original)
    with path.open(newline="", encoding="utf-8") as stream:
        loaded = [{"id": row["id"], "parcels": int(row["parcels"])} for row in csv.DictReader(stream)]
    returned = json.loads(mock_api(json.dumps(loaded)))
assert returned == original
print([row["id"] for row in returned])
print(sum(row["parcels"] for row in returned))
