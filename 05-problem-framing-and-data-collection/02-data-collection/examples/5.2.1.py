import json
payload = '{"orders":[{"id":"A","items":2},{"id":"B","items":4}]}'
orders = json.loads(payload)["orders"]
assert all(set(row) == {"id", "items"} for row in orders)
print([row["items"] for row in orders])
