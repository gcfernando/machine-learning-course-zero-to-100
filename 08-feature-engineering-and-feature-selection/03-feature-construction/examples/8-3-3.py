query = 5
# event day, available day, amount in currency units
records=[(1,1,10),(4,6,30),(7,7,50)]
known=[r for r in records if r[0]<=query and r[1]<=query]
mean=sum(r[2] for r in known)/len(known) if known else None
print(len(known),mean)
print(query-max(r[0] for r in known) if known else None)
assert all(r[1]<=query for r in known)
