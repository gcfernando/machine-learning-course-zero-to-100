import numpy as np
from decimal import Decimal, localcontext
from scipy.special import logsumexp
scores = np.array([1000., 1001.], dtype=np.float64)
with np.errstate(over="ignore"):
    naive = np.log(np.exp(scores).sum())
with localcontext() as context:
    context.prec = 80
    reference = float((Decimal(1000).exp()+Decimal(1001).exp()).ln())
print(bool(np.isfinite(naive)), round(float(logsumexp(scores))-reference, 12))
for epsilon in [1., 1e-8]:
    A = np.array([[1.,1.],[1.,1.+epsilon]])
    y = A @ np.array([1.,1.])
    changed = y + np.array([0.,1e-8])
    beta = np.linalg.lstsq(A, changed, rcond=None)[0]
    print(format(np.linalg.cond(A), ".3g"), (np.round(beta, 6) + 0.0).tolist())
assert abs(float(logsumexp(scores))-reference) < 1e-10
