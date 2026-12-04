import numpy as np
from sklearn.random_projection import GaussianRandomProjection
from sklearn.decomposition import PCA
query = [0,0,1,2,1]
rng=np.random.default_rng(7)
training=rng.normal(size=(20,5))
random=GaussianRandomProjection(n_components=3,random_state=7).fit(training)
pca=PCA(3).fit(training)
pair=np.array([[0,0,0,0,0],query])
raw_distance=np.linalg.norm(pair[1]-pair[0])
print(round(float(raw_distance),4))
for model in [random,pca]:
    transformed=model.transform(pair)
    distance=np.linalg.norm(transformed[1]-transformed[0])
    print(round(float(distance),4),round(float(abs(distance/raw_distance-1)),4))
