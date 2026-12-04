"""Synthetic CPU lab. Compare uncertainty for sparse, established and new stores."""
from math import ceil, sqrt
from statistics import mean
import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF

# Prior group mean N(10,1) and independent observation noise N(0,4).
groups = {"small": [13,19], "large": [14,18]*10, "new": []}
held_out = {"small": 13, "large": 16, "new": 9}
pooled = mean(groups["small"] + groups["large"])
for name, data in groups.items():
    posterior = (sum(data) + 4*10)/(len(data)+4)
    sd = sqrt(4/(len(data)+4))
    separate = mean(data) if data else None
    target = held_out[name]
    print(name, "n", len(data), "posterior mean/sd", round(posterior,3), round(sd,3),
          "absolute error (pool, separate, hierarchical)", abs(pooled-target),
          abs(separate-target) if separate is not None else "undefined", abs(posterior-target))

x = np.array([[0.],[1.],[2.]])
gp = GaussianProcessRegressor(kernel=RBF(length_scale=1), alpha=.1, optimizer=None)
gp.fit(x, [0.,1.,0.])
predictions, deviations = gp.predict([[1.],[6.]], return_std=True)
print("GP latent predictions", predictions.round(3), "standard deviations", deviations.round(3))
assert deviations[0] < deviations[1]

def cutoff(scores, alpha):
    rank = ceil((len(scores)+1)*(1-alpha))
    return sorted(scores)[rank-1] if rank <= len(scores) else float("inf")

# Separate training, calibration and evaluation observations.
training = [9,10,11]
constant = mean(training)
calibration = [9,12,8,14]
radius = cutoff([abs(y-constant) for y in calibration], .4)
for name, actual in [("evaluation",[9,10,12,15]),("shifted",[15,16,17,18])]:
    hit = sum(abs(y-constant) <= radius for y in actual)
    print(name, "covered", hit, "of", len(actual), "width", 2*radius)

# The held-out true label for each calibration row supplies its score.
cal_true_p = [.75,.72,.69,.66,.63,.61,.41,.35,.30]
threshold = cutoff([1-p for p in cal_true_p], .1)
# All rows use the same four-label classifier output space.
evaluation = [([.55,.35,.10,0.],0),([.8,.15,.05,0.],1),([.25]*4,2)]
assert all(len(probs)==4 and abs(sum(probs)-1)<1e-12 for probs,_ in evaluation)
sizes, hits = [], 0
for probs, true_label in evaluation:
    accepted = [i for i,p in enumerate(probs) if 1-p<=threshold]
    hits += true_label in accepted
    sizes.append(len(accepted))
print("label-set coverage", hits, "of", len(evaluation), "set sizes", sizes)
assert sizes == [2,1,0] and hits == 1
