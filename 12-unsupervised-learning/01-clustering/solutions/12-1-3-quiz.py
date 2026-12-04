from sklearn.cluster import DBSCAN
query = .15
points=[[0],[.1],[.2],[3],[3.1],[3.2],[9]]
labels=DBSCAN(eps=query,min_samples=3).fit_predict(points)
print(labels.tolist())
print("noise",int((labels==-1).sum()))
assert len(labels)==len(points)
