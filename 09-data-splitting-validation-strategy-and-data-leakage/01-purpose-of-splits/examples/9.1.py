roles = {"train": list(range(6)), "development": [6,7], "test": [8,9]}
for role, ids in roles.items():
    print(role, len(ids))
assert set(roles["train"]).isdisjoint(roles["test"])
assert set(roles["development"]).isdisjoint(roles["test"])
