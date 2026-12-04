import pandas as pd
orders = pd.DataFrame({"order": ["A","B","C"], "store": ["S1","S1","S9"]})
stores = pd.DataFrame({"store": ["S1"], "name": ["North"]})
joined = orders.merge(stores, on="store", how="left", validate="many_to_one", indicator=True)
print(len(joined), int((joined["_merge"] == "left_only").sum()))
conflict = pd.concat([stores, pd.DataFrame({"store":["S1"],"name":["Harbor"]})])
print(len(orders.merge(conflict, on="store", how="left")))
try:
    orders.merge(conflict, on="store", how="left", validate="many_to_one")
except pd.errors.MergeError:
    print("Rejected ambiguous lookup")
else:
    raise AssertionError("conflicting lookup accepted")
