"""Small end-to-end comparison on new synthetic orders."""
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor, StackingRegressor
from sklearn.model_selection import KFold
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
rng=np.random.default_rng(42)
def sample(n):
    x=rng.uniform(-2,2,(n,2))
    return x,3+x[:,0]**2+2*x[:,1]+rng.normal(0,.15,n)
train,y=sample(100)
test,truth=sample(40)
forest=RandomForestRegressor(n_estimators=30,min_samples_leaf=2,random_state=17)
boost=GradientBoostingRegressor(n_estimators=40,max_depth=2,random_state=17)
stack=StackingRegressor(estimators=[("forest",forest),("boost",boost)],final_estimator=Ridge(),cv=KFold(2,shuffle=True,random_state=5))
for name,model in [("forest",forest),("boost",boost),("stack",stack)]:
    predictions=model.fit(train,y).predict(test)
    assert len(predictions)==40
    print(name,round(mean_absolute_error(truth,predictions),3),"minutes MAE")
