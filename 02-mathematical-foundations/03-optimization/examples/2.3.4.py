import numpy as np
b = np.array([3., .5])
penalty = 1.
w = np.zeros(2)
step = 1.
z = w - step*(w-b)
updated = np.sign(z)*np.maximum(np.abs(z)-step*penalty, 0)
def objective(v):
    return .5*np.sum((v-b)**2)+penalty*np.sum(np.abs(v))
print(updated.tolist(), float(objective(w)), float(objective(updated)))
assert np.allclose(updated, [2., 0.])
