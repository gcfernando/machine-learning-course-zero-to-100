"""Calculate lag summaries and one additive Holt-Winters update from frozen history."""
import numpy as np


def lag_summaries(values):
    series = np.array(values, dtype=float)
    centered = series-series.mean()
    lag2 = centered[2:] @ centered[:-2] / (centered @ centered)
    design = np.column_stack((np.ones(len(series)-2),series[1:-1],series[:-2]))
    coeff = np.linalg.lstsq(design, series[2:], rcond=None)[0]
    return lag2, coeff[-1]


def seasonal_step(level, trend, old_season, observed, alpha, beta, gamma):
    projected = level + trend
    updated = alpha*(observed-old_season) + (1-alpha)*projected
    slope = beta*(updated-level) + (1-beta)*trend
    season = gamma*(observed-projected) + (1-gamma)*old_season
    return updated, slope, season


if __name__ == "__main__":
    time = np.arange(8.)
    pattern = np.array([-1.5, 1.5]*4)
    series = 3.5 + time + pattern
    design = np.column_stack((np.ones(8), time, np.tile([-1.,1.],4)))
    fit = np.linalg.lstsq(design,series,rcond=None)[0]
    assert np.allclose(fit,[3.5,1,1.5]) and np.allclose(series-design@fit,0)
    # The overall mean changes between the first and second pair of cycles.
    assert series[4:].mean()-series[:4].mean()==4
    assert np.allclose(series[2:]-series[:-2],2)
    data = [1,3,2,4,3,6,2,5,4,7]
    acf,pacf=lag_summaries(data)
    assert np.allclose(lag_summaries(np.asarray(data)*3+20),[acf,pacf])
    print("lag two ACF and OLS PACF:", round(acf,4), round(pacf,4))
    assert np.allclose(seasonal_step(10,1,2,15,.5,.5,.25),[12,1.5,2.5])
    assert np.allclose(seasonal_step(10,1,2,11,.5,.5,.25),[10,.5,1.5])
    simple_level = 10
    for new in [14,12]:
        simple_level = .25*new + .75*simple_level
    assert simple_level==11.25
    print("simple level", simple_level, "seasonal update", seasonal_step(10,1,2,15,.5,.5,.25))
