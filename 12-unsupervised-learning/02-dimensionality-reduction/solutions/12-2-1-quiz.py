import numpy as np
from sklearn.decomposition import PCA,TruncatedSVD
query = (2,4)
X=np.array([[0,0],[1,1],[2,4],[3,9]],dtype=float)
pca=PCA(n_components=query[0]).fit(X[:query[1]])
svd=TruncatedSVD(n_components=1,random_state=0).fit(X)
print(np.round(pca.explained_variance_ratio_,4).tolist())
print(pca.transform(X).shape,svd.transform(X).shape)
print(round(float(np.mean((X-pca.inverse_transform(pca.transform(X)))**2)),6))
