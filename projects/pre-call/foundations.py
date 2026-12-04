"""Trace the mathematical foundations on four training-cohort calls and a frozen prediction."""
from collections import Counter
import math

import numpy as np

from contract import ROOT
from orientation import inputs, read_calls
from portable_approval import TRUSTED_SHA256
from service import predict, sigmoid, trusted_load


def squared_loss(probability, outcomes):
    return float(np.mean((probability - outcomes) ** 2))


def slope(probability, outcomes):
    return float(2 * np.mean(probability - outcomes))


def main():
    rows = read_calls()[:4]
    y = np.array([int(r["subscribed_within_7d"]) for r in rows])
    channels = [r["channel"] for r in rows]
    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    print("2   outcomes:", y.tolist(), "mean:", y.mean())

    request = inputs(rows[2])
    count = (request["prior_contacts"] - model["mean"]) / model["scale"]
    x = np.array([count] + [float(request["channel"] == name) for name in model["categories"]])
    score = float(x @ model["coefficients"] + model["intercept"])
    probability = sigmoid(score * model["calibration_coefficient"] + model["calibration_intercept"])
    assert abs(probability - predict(model, request)["probability_subscribed"]) < 1e-12
    print("2.1 score and probability:", round(score, 6), round(probability, 6))

    matrix = np.array([[int(name == category) for category in model["categories"]] for name in channels])
    print("2.1.1 channel matrix:", matrix.tolist(), "column totals:", matrix.sum(axis=0).tolist())
    phone = matrix[:, 1]
    projection = phone * ((phone @ y) / (phone @ phone))
    print("2.1.2 projection on phone:", projection.tolist(), "residual dot phone:", (y - projection) @ phone)

    singular_values = np.linalg.svd(matrix, compute_uv=False)
    print("2.1.3 singular values:", np.round(singular_values, 6).tolist())
    channel_means = np.linalg.lstsq(matrix, y, rcond=None)[0]
    print("2.1.4 least-squares email, phone:", np.round(channel_means, 6).tolist())

    q = 0.25
    print("2.2 loss at 0.25 and 0.5:", squared_loss(q, y), squared_loss(0.5, y))
    print("2.2.1 local slope:", slope(q, y))
    w = np.array([0.25, 0.75])
    gradient = 2 * matrix.T @ (matrix @ w - y) / len(y)
    hessian = 2 * matrix.T @ matrix / len(y)
    print("2.2.2 gradient and second derivatives:", gradient.tolist(), hessian.tolist())

    area = (0.5 - q) * (slope(q, y) + slope(0.5, y)) / 2
    assert np.isclose(area, squared_loss(0.5, y) - squared_loss(q, y))
    print("2.2.3 accumulated loss change:", area)

    # Propagate a value and its derivative through subtraction, squaring and averaging.
    residuals = q - y
    tangent = np.ones(len(y))
    propagated = np.mean(2 * residuals * tangent)
    assert np.isclose(propagated, slope(q, y))
    print("2.2.4 derivative propagated through the mean:", propagated)
    h = 0.0001
    finite = (squared_loss(q + h, y) - squared_loss(q - h, y)) / (2 * h)
    print("2.2.5 centered difference:", round(finite, 8))
    assert np.isclose(finite, propagated)

    choices = [0.25, 0.50, 0.75]
    print("2.3 candidate and loss:", [(v, squared_loss(v, y)) for v in choices])
    print("2.3.1 minimum on closed interval:", y.mean(), squared_loss(y.mean(), y))
    q_new = q - 0.25 * slope(q, y)
    print("2.3.2 after one step:", q_new, squared_loss(q_new, y))

    cap = 0.4
    constrained = min(float(y.mean()), cap)
    multiplier = -slope(constrained, y)
    print("2.3.3 capped solution, multiplier:", constrained, round(multiplier, 6))
    trial = w.copy()
    for col in range(matrix.shape[1]):
        trial[col] = y[matrix[:, col] == 1].mean()
        print("2.3.4 one coordinate updated:", trial.tolist())
    print("2.3.4 soft threshold example:", round(max(trial[0] - 0.1, 0.0), 6))

    counts = Counter(y.tolist())
    entropy = -sum((n / len(y)) * math.log2(n / len(y)) for n in counts.values())
    print("2.4 outcome entropy in bits:", entropy)
    pairs = Counter(zip(channels, y.tolist()))
    information = 0.0
    for (name, outcome), n in pairs.items():
        joint = n / len(y)
        independent = channels.count(name) / len(y) * counts[outcome] / len(y)
        information += joint * math.log2(joint / independent)
    print("2.4.1 mutual information in bits:", information)

    print("2.5 displayed estimate and action:", round(100 * probability, 1),
          probability >= model["threshold"])
    for z in [-1000, 0, 1000]:
        print("2.5.1 sigmoid probe:", z, sigmoid(z))
    assert sigmoid(0) == 0.5 and 0 <= sigmoid(-1000) <= sigmoid(0) <= sigmoid(1000) <= 1


if __name__ == "__main__":
    main()

