from sklearn.preprocessing import QuantileTransformer
query = 100
transform=QuantileTransformer(n_quantiles=5,output_distribution="uniform",random_state=0).fit([[0],[10],[20],[30],[40]])
encoded=transform.transform([[query]])
print(round(float(encoded[0,0]),3))
print(float(transform.inverse_transform(encoded)[0,0]))
assert 0<=encoded[0,0]<=1
