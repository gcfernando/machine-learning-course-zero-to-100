import numpy as np
query = [0,2,8,10]
points=np.asarray(query,dtype=float)
centers=np.array([0.,10.])
assigned=np.argmin((points[:,None]-centers[None,:])**2,axis=1)
updated=np.array([points[assigned==i].mean() for i in [0,1]])
print(assigned.tolist())
print(updated.tolist())
print(float(np.sum((points-updated[assigned])**2)))
assert np.all(np.isfinite(updated))
