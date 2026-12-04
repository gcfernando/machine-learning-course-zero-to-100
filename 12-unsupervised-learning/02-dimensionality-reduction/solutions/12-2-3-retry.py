import numpy as np
from sklearn.neural_network import MLPRegressor
query = 2.0
x=np.linspace(-1,1,20)
X=np.column_stack([x,2*x])
network=MLPRegressor(hidden_layer_sizes=(1,),activation="tanh",solver="lbfgs",random_state=0,max_iter=2000,tol=1e-8).fit(X,X)
raw=np.array([[query,2*query]])
reconstructed=network.predict(raw)
print(np.round(reconstructed,4).tolist())
print(round(float(np.mean((raw-reconstructed)**2)),6))
assert reconstructed.shape==raw.shape and np.isfinite(reconstructed).all()
