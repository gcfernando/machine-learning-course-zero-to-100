from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score,davies_bouldin_score,calinski_harabasz_score,adjusted_rand_score
query = 2
X=[[0],[1],[2],[8],[9],[10]]
labels=KMeans(n_clusters=query,n_init=10,random_state=0).fit_predict(X)
print(round(silhouette_score(X,labels),4))
print(round(davies_bouldin_score(X,labels),4))
print(round(calinski_harabasz_score(X,labels),4))
print(round(adjusted_rand_score([0,0,0,1,1,1],labels),4))
