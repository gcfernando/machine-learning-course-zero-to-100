groups = {"A": {"selected": 3,"total": 4}, "B": {"selected": 1,"total": 4}}
for group, counts in groups.items():
    print(group, counts["selected"]/counts["total"])
print("selection gap", 3/4-1/4)
