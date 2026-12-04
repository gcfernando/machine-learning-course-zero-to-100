import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Lasso
query = [6,0]
training=np.array([[i,i%2] for i in range(10)],dtype=float)
target=2*training[:,0]
model=make_pipeline(StandardScaler(),Lasso(alpha=.1,max_iter=10000)).fit(training,target)
coefs=model[-1].coef_
print(np.round(coefs,4).tolist())
print(round(float(model.predict([query])[0]),4))
assert abs(coefs[1])<1e-8
