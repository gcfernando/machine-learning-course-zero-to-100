january = [("A",1),("B",1)]
february = [("A",2),("C",2)]
known = {customer for customer,month in january}
existing = [row for row in february if row[0] in known]
new = [row for row in february if row[0] not in known]
print("existing", existing)
print("new", new)
assert {r[0] for r in january}.isdisjoint(r[0] for r in new)
