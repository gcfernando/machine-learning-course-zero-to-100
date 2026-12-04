import numpy as np
from sklearn.mixture import GaussianMixture
query = 5
model=GaussianMixture(n_components=2,random_state=7,n_init=5,reg_covar=.01).fit([[0],[1],[2],[8],[9],[10]])
prob=model.predict_proba([[query]])[0]
order=np.argsort(model.means_.ravel())
print(np.round(model.means_.ravel()[order],3).tolist())
print(np.round(prob[order],4).tolist())
print(round(float(model.bic(np.array([[0],[1],[2],[8],[9],[10]]))),3))
assert np.isclose(prob.sum(),1)
