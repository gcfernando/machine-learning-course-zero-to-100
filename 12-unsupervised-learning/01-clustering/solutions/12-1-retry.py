import numpy as np
from sklearn.cluster import KMeans
query = 5
model=KMeans(n_clusters=2,n_init=10,random_state=0).fit([[0],[1],[2],[8],[9],[10]])
centers=model.cluster_centers_.ravel()
assigned=model.predict([[query]])[0]
print(np.round(np.sort(centers),3).tolist())
print(round(float(centers[assigned]),3))
assert len(set(model.labels_))==2
