import numpy as np
counts = np.array([[2, 3], [4, 5]], dtype=np.int64)
print(counts.shape)
print(counts[1, 0])
print((counts + 1).tolist())
