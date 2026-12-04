import numpy as np
from sklearn.model_selection import KFold
from sklearn.feature_selection import SelectKBest,f_regression
from sklearn.linear_model import LinearRegression
from sklearn.inspection import permutation_importance
query = [21,1]
X=np.array([[i,i%2] for i in range(15)],dtype=float)
y=2*X[:,0]+np.array([.1,-.1,0]*5)
selected=np.zeros(2,dtype=int)
for fit_ids,valid_ids in KFold(3,shuffle=True,random_state=7).split(X):
    selector=SelectKBest(f_regression,k=1).fit(X[fit_ids],y[fit_ids])
    selected+=selector.get_support()
    model=LinearRegression().fit(selector.transform(X[fit_ids]),y[fit_ids])
    held=selector.transform(X[valid_ids])
    imp=permutation_importance(model,held,y[valid_ids],n_repeats=3,random_state=0,scoring="neg_mean_absolute_error")
    assert imp.importances_mean[0]>0
    prediction=model.predict(held)
    validation_mae=float(np.mean(np.abs(y[valid_ids]-prediction)))
    print(selector.get_support().tolist(),np.round(model.coef_,4).tolist(),round(validation_mae,4),np.round(imp.importances_mean,4).tolist())
print(selected.tolist())
final_selector=SelectKBest(f_regression,k=1).fit(X,y)
final_model=LinearRegression().fit(final_selector.transform(X),y)
print(round(float(final_model.predict(final_selector.transform([query]))[0]),4))
