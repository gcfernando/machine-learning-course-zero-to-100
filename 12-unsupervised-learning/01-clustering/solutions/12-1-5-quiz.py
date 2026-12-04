from sklearn.cluster import Birch
query = 1.0
model=Birch(threshold=query,n_clusters=2).fit([[0],[1],[2],[8],[9],[10]])
print(model.labels_.tolist())
print(len(model.subcluster_centers_))
assert len(model.labels_)==6
