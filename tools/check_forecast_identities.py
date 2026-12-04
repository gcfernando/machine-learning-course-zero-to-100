"""Independent numerical identities for the forecast-origin companion."""
from pathlib import Path
import runpy
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
api=runpy.run_path(str(ROOT/'19-time-series-analysis-and-forecasting/forecast-origin-lab.py'))

# A constant-drift series is identified by its historical increments.
for slope in [-2.,0.,.5,3.]:
    history=[5+slope*i for i in range(5)]
    assert np.isclose(api['drift_forecast'](history,3),history[-1]+3*slope)

# Generate a distinct seasonal regression, then recover its known coefficient.
x=np.array([0.,1.,2.,0.,1.,3.])
for effect in [-2.,.5,4.]:
    base=np.array([10.,20.,10.,20.,10.,20.])
    y=base+effect*x
    beta,prediction=api['seasonal_forecast'](y,x,2.,2)
    assert np.isclose(beta,effect) and np.isclose(prediction,10+effect*2)

# Posterior precision combines the predicted state and observation precisions.
for measurement_variance in [.25,2.,9.]:
    predicted_variance=1.5+0.5
    mean,var=api['update'](3.,1.5,7.,.5,measurement_variance)
    precision=1/predicted_variance+1/measurement_variance
    expected_var=1/precision
    expected_mean=expected_var*(3/predicted_variance+7/measurement_variance)
    assert np.isclose(mean,expected_mean) and np.isclose(var,expected_var)
    assert np.allclose(api['update'](mean,var,None,.5,measurement_variance),[mean,var+.5])

# Identify a different two-series coefficient matrix from exact ordered samples.
coefficient=np.array([[.4,.1],[.2,.3]])
history=[np.array([3.,1.])]
for _ in range(5):history.append(history[-1]@coefficient)
fitted=api['fit_var'](history)
assert np.allclose(fitted,coefficient)
for current in [[2.,4.],[-1.,3.],[0.,0.]]:
    assert np.allclose(np.array(current)@fitted,np.array(current)@coefficient)
print('PASS independent drift, seasonal-regression, Bayesian-update and VAR identities')

structure=runpy.run_path(str(ROOT/'19-time-series-analysis-and-forecasting/series-structure.py'))
values=np.array([1.,3.,2.,4.,3.,6.,2.,5.,4.,7.])
acf,pacf=structure['lag_summaries'](values)
center=values.mean()
reference=sum((values[i]-center)*(values[i-2]-center) for i in range(2,len(values)))/sum((x-center)**2 for x in values)
assert np.isclose(acf,reference)
near=np.column_stack([np.ones(len(values)-2),values[1:-1]])
y=values[2:];far=values[:-2]
y_resid=y-near@np.linalg.lstsq(near,y,rcond=None)[0]
x_resid=far-near@np.linalg.lstsq(near,far,rcond=None)[0]
assert np.isclose(pacf,(x_resid@y_resid)/(x_resid@x_resid))
assert structure['seasonal_step'](10,1,2,15,0,0,0)==(11,1,2)
assert structure['seasonal_step'](10,1,2,15,1,1,1)==(13,3,4)
print('PASS independent lag-statistic identities and seasonal-update boundary weights')

assert np.isclose(api['forecast_with_ar_errors']([1.,2.5,.25,2.125],[0.,1.,0.,1.],2.,.5),4.0625)
print('PASS independent fitted regression-with-AR-errors case')
