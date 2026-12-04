import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from scipy import stats

x = np.array([[1.0], [2.0], [3.0]])
y = np.array([3.0, 5.0, 7.0])
prepare = ColumnTransformer([("number", StandardScaler(), [0])])
model = make_pipeline(prepare, LinearRegression())
model.fit(x, y)
print(model.predict([[4.0]]).round(6).tolist())
print(prepare.transform(x).shape)
cv = KFold(n_splits=3)
scores = cross_val_score(model, x, y, cv=cv, scoring="neg_mean_absolute_error")
print(np.abs(scores).round(6).tolist())
print("baseline", float(y.mean()))
print("training mean", float(stats.describe(y).mean))
