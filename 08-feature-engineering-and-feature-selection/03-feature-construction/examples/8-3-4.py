query = [2,4,6]
features={"count":len(query),"sum":sum(query),"mean":sum(query)/len(query) if query else None}
print(features)
assert features["count"]==len(query)
