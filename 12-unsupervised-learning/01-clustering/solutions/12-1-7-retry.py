import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
query = 6
points=np.array([2.,query,8.])
means=np.array([0.,10.])
weights=np.exp(-((points[:,None]-means)**2)/(2*4))
responsibility=weights/weights.sum(axis=1,keepdims=True)
updated=(responsibility*points[:,None]).sum(axis=0)/responsibility.sum(axis=0)
print(np.round(responsibility,4).tolist())
print(np.round(updated,4).tolist())
new_weights=responsibility.sum(axis=0)/len(points)
new_variances=(responsibility*(points[:,None]-updated)**2).sum(axis=0)/responsibility.sum(axis=0)
print(np.round(new_weights,4).tolist(),np.round(new_variances,4).tolist())
a=KMeans(2,n_init=1,random_state=0).fit_predict(points[:,None])
b=KMeans(2,n_init=1,random_state=1).fit_predict(points[:,None])
print(round(adjusted_rand_score(a,b),3))
assert np.allclose(responsibility.sum(axis=1),1)
bootstrap=KMeans(2,n_init=1,random_state=0).fit(points[[0,0,2],None])
full=KMeans(2,n_init=1,random_state=0).fit(points[:,None])
print(round(adjusted_rand_score(full.predict(points[:,None]),bootstrap.predict(points[:,None])),3))
