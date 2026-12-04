import numpy as np
x = np.array([1., 2.])
A = np.diag([2., 3.])
gradient = (A + A.T) @ x
print(float(x @ A @ x), gradient.tolist())
h = 1e-5
numeric = []
for i in range(len(x)):
    delta = np.zeros_like(x)
    delta[i] = h
    numeric.append(((x+delta) @ A @ (x+delta) - (x-delta) @ A @ (x-delta))/(2*h))
assert np.allclose(numeric, gradient, atol=1e-8)
print(np.round(numeric, 6).tolist())
