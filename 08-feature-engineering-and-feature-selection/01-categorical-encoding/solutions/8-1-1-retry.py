from sklearn.preprocessing import OneHotEncoder
query = "Purple"
encoder=OneHotEncoder(categories=[["Red","Blue","Green"]],handle_unknown="ignore",sparse_output=False)
encoder.fit([["Red"],["Blue"],["Green"]])
row=encoder.transform([[query]])[0]
assert len(row)==3 and row.sum() in [0,1]
print(row.astype(int).tolist())
print(int(row.sum()))
