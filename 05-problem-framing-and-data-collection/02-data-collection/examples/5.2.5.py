record = {"order_id": "A", "items": 2, "name": "Fictional Customer"}
allowed = {"order_id", "items"}
model_row = {key: value for key,value in record.items() if key in allowed}
print(sorted(model_row))
assert "name" not in model_row
