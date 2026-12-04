import numpy as np
from scipy.sparse import csr_matrix
from timeit import repeat

grid = np.arange(6, dtype=np.int64).reshape(2, 3)
view = grid[0, :]
copied = grid[0, :].copy()
view[0] = 9
print(grid.tolist(), copied.tolist())
print(grid.shape, view.shape, grid.dtype.name, grid.nbytes)
print((grid + np.array([10, 20, 30])).tolist())
sparse = csr_matrix(grid)
print("sparse bytes", sparse.data.nbytes + sparse.indices.nbytes + sparse.indptr.nbytes)
counts = np.arange(10_000)
loop = lambda: sum(int(x) * 2 for x in counts)
vector = lambda: int((counts * 2).sum())
assert loop() == vector()
loop_seconds = min(repeat(loop, number=2, repeat=3))
vector_seconds = min(repeat(vector, number=2, repeat=3))
print("same results", loop() == vector())
print("positive measured times", loop_seconds > 0 and vector_seconds > 0)
