rows = [{"order_id": "A", "items": 2}, {"order_id": "B", "items": 2}]
ids = [row["order_id"] for row in rows]
print(len(rows), len(set(ids)))
assert len(ids) == len(set(ids))
