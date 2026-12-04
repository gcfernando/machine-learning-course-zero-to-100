import numpy as np
values = np.array([[2, 3], [4, 5]], dtype=np.float64)
print(values[:, 0].tolist())
print((values + np.array([10, 20])).tolist())
print((values @ np.array([1, 2])).tolist())
print(np.linalg.solve(np.array([[1., 0.], [0., 2.]]), [3., 8.]).tolist())
rng = np.random.default_rng(42)
draw = rng.integers(0, 10, size=3)
print(draw.tolist())
