import numpy as np
from sklearn.decomposition import PCA
query = [5,10]
model=PCA(1).fit([[1,2],[2,4],[3,6]])
compressed=model.transform([query])
restored=model.inverse_transform(compressed)
print(compressed.shape)
print(np.round(restored,4).tolist())
print(round(float(np.mean((np.array([query])-restored)**2)),6))
