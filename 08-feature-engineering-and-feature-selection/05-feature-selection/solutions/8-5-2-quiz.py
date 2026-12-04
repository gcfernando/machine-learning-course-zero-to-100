import numpy as np
from sklearn.feature_selection import SequentialFeatureSelector
from sklearn.linear_model import LinearRegression
query = [11,1]
training=np.array([[i,i%2] for i in range(9)])
target=2*training[:,0]
selector=SequentialFeatureSelector(LinearRegression(),n_features_to_select=1,cv=3,scoring="neg_mean_absolute_error").fit(training,target)
model=LinearRegression().fit(selector.transform(training),target)
print(selector.get_support().tolist())
print(round(float(model.predict(selector.transform([query]))[0]),4))
assert selector.get_support().tolist()==[True,False]
