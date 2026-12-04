import numpy as np
scores = np.array([1000., 1001.], dtype=np.float64)
shifted = scores - scores.max()
probability = np.exp(shifted)/np.exp(shifted).sum()
print(np.round(probability, 6).tolist())
print(.1 + .2 == .3, (1e16 + 1)-1e16)
assert np.isclose(probability.sum(), 1)
assert np.isfinite(probability).all()
