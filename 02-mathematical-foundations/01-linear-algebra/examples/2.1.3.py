import numpy as np
from scipy.linalg import lu
A = np.array([[3., 0.], [0., 1.]])
U, s, Vt = np.linalg.svd(A)
rank_one = np.outer(U[:, 0] * s[0], Vt[0])
print(s.tolist(), rank_one.tolist())
Q, R = np.linalg.qr(A)
P, L, upper = lu(A)
C = np.linalg.cholesky(A)
assert np.allclose(Q @ R, A)
assert np.allclose(P @ L @ upper, A)
assert np.allclose(C @ C.T, A)
print(np.linalg.eigvalsh(A).tolist())
