import numpy as np

a = np.arange(6, dtype=np.float32).reshape(2, 3)
b = np.ones((3, 4), dtype=np.float32)
result = a @ b
print(result.tolist())
print(result.shape, result.nbytes)
print("multiplications", 2 * 3 * 4)
print("input bytes", a.nbytes + b.nbytes)
