"""Run from the course folder with Python, NumPy and SciPy installed."""
import numpy as np
from scipy.optimize import minimize_scalar

# Day of exit, failure flag and maintenance-plan indicator (all enter at day 0).
times = np.array([1, 2, 3, 4, 5, 6, 7, 8])
events = np.array([1, 1, 0, 1, 1, 0, 1, 1], dtype=bool)
plan = np.array([1, 0, 0, 1, 0, 1, 1, 0])
failures = np.flatnonzero(events)

def negative_log_likelihood(beta):
    total = 0.0
    for i in failures:
        risk = times >= times[i]
        total += np.logaddexp.reduce(beta * plan[risk]) - beta * plan[i]
    return total

fit = minimize_scalar(negative_log_likelihood, bounds=(-8, 8), method="bounded")
assert fit.success and abs(fit.x) < 7.9
survival = 1.0
baseline_hazard = 0.0
print("day | at risk | KM survival | Cox survival (plan=1)")
for i in failures:
    risk = times >= times[i]
    survival *= 1 - 1 / risk.sum()
    baseline_hazard += 1 / np.exp(fit.x * plan[risk]).sum()
    cox_survival = np.exp(-baseline_hazard * np.exp(fit.x))
    print(times[i], risk.sum(), round(survival, 3), round(cox_survival, 3))
print("hazard ratio", round(np.exp(fit.x), 3))
assert survival == 0 and negative_log_likelihood(fit.x) <= negative_log_likelihood(0)
