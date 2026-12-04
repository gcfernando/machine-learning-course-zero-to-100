rows = [("A", 2), ("B", None), ("C", -1), ("A", 2)]
print("raw", len(rows))
print("missing", sum(value is None for key,value in rows))
print("invalid", sum(value is not None and value < 0 for key,value in rows))
print("repeated IDs", len(rows)-len({key for key,value in rows}))
