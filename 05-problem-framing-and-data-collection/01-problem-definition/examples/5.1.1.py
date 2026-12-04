orders = {"A": 1, "B": 4, "C": 5}
flagged = [key for key, items in orders.items() if items >= 4]
print(flagged)
print("work items", len(flagged))
