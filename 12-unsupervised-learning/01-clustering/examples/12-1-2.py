from sklearn.cluster import AgglomerativeClustering
query = "complete"
model=AgglomerativeClustering(n_clusters=2,linkage=query,compute_distances=True).fit([[0],[1],[7],[8]])
print(model.labels_.tolist())
print(model.children_.tolist())
print([round(x,3) for x in model.distances_])
assert len(set(model.labels_))==2
