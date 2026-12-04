import numpy as np
from sklearn.decomposition import PCA
query = [5,10]
transform=PCA(n_components=1).fit([[1,2],[2,4],[3,6]])
encoded=transform.transform([query])
reconstructed=transform.inverse_transform(encoded)
print(transform.n_components_)
print(np.round(reconstructed,4).tolist())
print(round(float(np.mean((np.asarray([query])-reconstructed)**2)),6))
assert transform.explained_variance_ratio_[0]>.9999
