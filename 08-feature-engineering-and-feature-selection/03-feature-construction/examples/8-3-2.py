from sklearn.preprocessing import PolynomialFeatures
query = [2,3]
poly=PolynomialFeatures(degree=2,include_bias=False).fit([[1,1]])
row=poly.transform([query])
print(poly.get_feature_names_out(["items","weight"]).tolist())
print(row.astype(int).tolist())
assert row.shape==(1,5)
