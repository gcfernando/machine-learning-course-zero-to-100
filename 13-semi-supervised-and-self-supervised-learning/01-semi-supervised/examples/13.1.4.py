from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
import numpy as np
X = np.array([[0.],[1.]])
y = np.array([0.,1.])
baseline = LinearRegression().fit(X,y)
teacher = KNeighborsRegressor(n_neighbors=1).fit(X,y)
unlabeled = np.array([[2.],[3.]])
pseudo = teacher.predict(unlabeled)
augmented = LinearRegression().fit(np.vstack([X,unlabeled]),np.r_[y,pseudo])
print(pseudo.tolist())
for model in [baseline,augmented]:
    p = float(model.predict([[4.]])[0])
    print(round(p,6), round(abs(4-p),6))
