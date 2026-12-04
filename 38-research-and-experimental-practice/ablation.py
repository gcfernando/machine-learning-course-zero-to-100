"""Matched synthetic regression study. Run from the course folder with NumPy."""
import numpy as np

def fit_predict(train, test, y):
    coef = np.linalg.lstsq(train, y, rcond=None)[0]
    return test @ coef

def design(signal, extra=None):
    cols = [np.ones(len(signal)), signal]
    if extra is not None:
        cols.append(extra)
    return np.column_stack(cols)

# Plan: freeze 24 training and 80 test rows, seeds 0..7, mean squared error.
# Hypothesis: the extra sensor lowers mean held-out error.
differences = []
for seed in range(8):
    rng = np.random.default_rng(seed)
    signal, extra, noise = rng.normal(size=(3,104))
    target = 2*signal + noise  # The extra sensor has no direct effect.
    base = design(signal)
    expanded = design(signal, extra)
    errors = []
    for features in (base, expanded):
        pred = fit_predict(features[:24], features[24:], target[:24])
        errors.append(float(np.mean((target[24:]-pred)**2)))
    differences.append(errors[1]-errors[0])
    print("seed", seed, "base and expanded MSE", np.round(errors,4))
print("mean paired change", round(np.mean(differences),4))
print("seeds harmed", sum(delta>0 for delta in differences), "of", len(differences))
# Positive control: an informative sensor changes the target-generating process.
control_y = target + 3*extra
for features in (base, expanded):
    pred = fit_predict(features[:24], features[24:], control_y[:24])
    print("positive control MSE at seed 7", round(float(np.mean((control_y[24:]-pred)**2)),4))
