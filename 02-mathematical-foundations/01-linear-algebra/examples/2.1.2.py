import numpy as np
v = np.array([3., 2.])
u = np.array([1., 0.])
projection = u * (u @ v) / (u @ u)
print(projection.tolist(), (v - projection).tolist())
A = np.array([[1., 2.], [0., 0.]])
print(np.linalg.matrix_rank(A), (A @ np.array([-2., 1.])).tolist())
assert np.isclose(projection @ (v - projection), 0)
