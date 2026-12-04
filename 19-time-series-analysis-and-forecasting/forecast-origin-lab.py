"""Run four forecast-origin calculations and changed-input checks on CPU."""
from math import isclose
import numpy as np


def drift_forecast(history, horizon):
    changes = np.diff(history)
    return history[-1] + horizon * changes.mean()


def seasonal_forecast(observed, known, next_x, period):
    # Regress seasonal differences through the origin, without an intercept.
    y = np.asarray(observed)
    x = np.asarray(known)
    dx = x[period:] - x[:-period]
    dy = y[period:] - y[:-period]
    if not np.any(dx):
        raise ValueError("the seasonal differences do not identify the coefficient")
    beta = (dx @ dy) / (dx @ dx)
    return beta, y[-period] + beta*(next_x-x[-period])


def forecast_with_ar_errors(observed, known, next_x, phi):
    # For a fixed AR(1) residual coefficient, transform each adjacent pair.
    x = np.asarray(known, dtype=float)
    y = np.asarray(observed, dtype=float)
    dx, dy = x[1:] - phi*x[:-1], y[1:] - phi*y[:-1]
    if not np.any(dx):
        raise ValueError("the transformed regressor must vary away from zero")
    beta = (dx @ dy) / (dx @ dx)
    return beta*next_x + phi*(y[-1]-beta*x[-1])


def update(mean, variance, measurement, process_noise, measurement_noise):
    prediction_variance = variance + process_noise
    if measurement is None:
        return mean, prediction_variance
    gain = prediction_variance / (prediction_variance + measurement_noise)
    return mean + gain*(measurement-mean), (1-gain)*prediction_variance


def fit_var(history):
    states = np.array(history, dtype=float)
    coefficient, _, rank, _ = np.linalg.lstsq(states[:-1], states[1:], rcond=None)
    if rank != states.shape[1]:
        raise ValueError("the training lags must identify both coefficients")
    return coefficient


if __name__ == "__main__":
    assert drift_forecast([10, 13, 12, 16], 2) == 20
    assert drift_forecast([8, 11, 12], 3) == 18
    print("drift forecasts: 20 and 18")

    x = [0, 0, 1, 0, 0, 1]
    y = [10, 20, 13, 20, 10, 23]
    beta, predicted = seasonal_forecast(y, x, 1, 2)
    assert beta == 3 and predicted == 13
    assert seasonal_forecast(y, x, 0, 2)[1] == 10
    assert seasonal_forecast(y, x, 2, 2)[1] == 16
    print("seasonal regressor: coefficient 3; forecasts 13, 10 and 16")

    for future_promotion, expected in [(0,.25),(1,3.25),(2,6.25)]:
        assert np.isclose(forecast_with_ar_errors([4,5,1,3.5], [0,1,0,1], future_promotion, .5),expected)
    print("regression with AR errors: 0.25, 3.25 and 6.25")

    assert update(10, 2, 14, 1, 1) == (13, .75)
    filtered, variance = update(10, 2, 14, 1, 9)
    assert isclose(filtered, 11) and isclose(variance, 2.25)
    assert update(filtered, variance, None, 1, 9) == (11, 3.25)
    print("filtered levels: 13 and 11; missing-reading variance 3.25")

    training = [[8, 2], [4.5, 1], [2.5, .5], [1.375, .25]]
    coefficient = fit_var(training)
    one_step = np.array(training[-1]) @ coefficient
    assert np.allclose(one_step, [.75, .125])
    assert np.allclose(np.array([2,4]) @ coefficient, [2,2])
    assert np.allclose(np.array([4,2]) @ coefficient, [2.5,1])
    try:
        fit_var([[1,2],[2,4],[4,8]])
    except ValueError:
        pass
    else:
        raise AssertionError("collinear lag columns should be rejected")
    print("VAR forecast: [0.75, 0.125]; retries [2, 2] and [2.5, 1]")
