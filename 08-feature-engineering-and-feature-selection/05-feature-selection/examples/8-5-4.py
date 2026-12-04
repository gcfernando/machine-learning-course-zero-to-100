import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.inspection import permutation_importance
query = [12,0]
train=np.array([[i,i%2] for i in range(10)],dtype=float)
y=2*train[:,0]
validation=np.array([[i,i%2] for i in range(10,20)],dtype=float)
y_validation=2*validation[:,0]
model=LinearRegression().fit(train,y)
importance=permutation_importance(model,validation,y_validation,n_repeats=5,random_state=0,scoring="neg_mean_absolute_error")
print(np.round(importance.importances_mean,4).tolist())
print(round(float(model.predict([query])[0]),4))
assert importance.importances_mean[0]>importance.importances_mean[1]
