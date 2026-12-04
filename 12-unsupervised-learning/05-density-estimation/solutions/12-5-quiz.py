import math
from sklearn.neighbors import KernelDensity
query = 1.0
model=KernelDensity(kernel="gaussian",bandwidth=.5).fit([[0],[1],[2]])
log_density=float(model.score_samples([[query]])[0])
print(round(log_density,4))
print(round(math.exp(log_density),4))
assert math.isfinite(log_density) and math.exp(log_density)>0
