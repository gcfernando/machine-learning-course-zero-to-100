import pandas as pd
table = pd.DataFrame({"van": ["A", "B", "C"], "parcels": [2, 5, 4]})
print(table.shape)
selected = table[table["parcels"] >= 4]
print(selected["van"].tolist())
print(selected["parcels"].sum())
