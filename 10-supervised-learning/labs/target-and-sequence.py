"""Compare two positive-response estimands and decode coupled labels."""
from itertools import product
import numpy as np
from sklearn.linear_model import GammaRegressor, QuantileRegressor
from sklearn.metrics import mean_gamma_deviance, mean_pinball_loss


def fit_models(scale):
    # Seven previous observations per shift, with known shift indicator at prediction time.
    x = np.repeat([0., 1.], 7).reshape(-1, 1)
    y = scale * np.r_[np.arange(1, 8), 2*np.arange(1, 8)]
    mean_model = GammaRegressor(alpha=0, tol=1e-10, max_iter=500).fit(x, y)
    upper_model = QuantileRegressor(quantile=.8, alpha=0, solver="highs").fit(x, y)
    return mean_model, upper_model


def decode(scores, switch_cost):
    # score[t, k] is a local score, not a probability.
    best = list(scores[0])
    parents = []
    for row in scores[1:]:
        previous = []
        next_best = []
        for state, local in enumerate(row):
            choices = [value - switch_cost*(prior != state) for prior, value in enumerate(best)]
            parent = max(range(len(choices)), key=choices.__getitem__)
            previous.append(parent)
            next_best.append(choices[parent] + local)
        parents.append(previous)
        best = next_best
    state = max(range(len(best)), key=best.__getitem__)
    path = [state]
    for step in reversed(parents):
        state = step[state]
        path.append(state)
    return tuple(reversed(path)), max(best)


def path_score(path, rows, cost):
    return sum(row[state] for row,state in zip(rows,path)) - cost*sum(a!=b for a,b in zip(path,path[1:]))


if __name__ == "__main__":
    future_x = np.array([[0.], [1.]])
    for scale in [1., 1.5]:
        mean, upper = fit_models(scale)
        mean_pred, upper_pred = mean.predict(future_x), upper.predict(future_x)
        assert np.allclose(mean_pred, scale*np.array([4.,8.]), rtol=1e-6)
        assert np.allclose(upper_pred, scale*np.array([6.,12.]))
        # Outcomes arrive only after predictions are fixed.
        observed = scale*np.array([3.,14.])
        print("scale", scale, "mean", mean_pred.round(3), "upper", upper_pred.round(3),
              "Gamma deviance", round(mean_gamma_deviance(observed,mean_pred),4),
              "pinball loss", round(mean_pinball_loss(observed,upper_pred,alpha=.8),4))
    try:
        GammaRegressor().fit([[0.],[1.]], [0.,1.])
    except ValueError:
        pass
    else:
        raise AssertionError("a zero target violates the Gamma response contract")

    rows = [(4,0),(0,3),(4,0)]
    for cost, expected in [(0,(0,1,0)),(2,(0,0,0))]:
        path, score = decode(rows, cost)
        assert path == expected
        assert score == max(path_score(p,rows,cost) for p in product(range(2),repeat=3))
        print("switch cost", cost, "path", path, "score", score)
    changed = [(4,0),(0,5),(4,0)]
    assert decode(changed,2) == ((0,1,0),9)
