from sklearn.feature_selection import VarianceThreshold
query = [5,1]
selector=VarianceThreshold().fit([[1,1],[2,1],[3,1]])
print(selector.get_support().tolist())
print(selector.transform([query]).tolist())
assert selector.get_support().tolist()==[True,False]
