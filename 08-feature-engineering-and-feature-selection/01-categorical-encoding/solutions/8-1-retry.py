from sklearn.preprocessing import OneHotEncoder
query = "Purple"
encoder = OneHotEncoder(categories=[["Red","Blue","Green"]],handle_unknown="ignore",sparse_output=False)
encoder.fit([["Red"],["Blue"],["Green"]])
result=encoder.transform([[query]])
assert result.shape==(1,3)
print(encoder.get_feature_names_out(["color"]).tolist())
print(result.astype(int).tolist())
