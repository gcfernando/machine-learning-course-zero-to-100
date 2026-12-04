import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression,Ridge,Lasso,ElasticNet,HuberRegressor,RANSACRegressor,QuantileRegressor,PoissonRegressor,GammaRegressor,TweedieRegressor,LogisticRegression,Perceptron
from sklearn.model_selection import GridSearchCV,KFold
from sklearn.metrics import mean_absolute_error,accuracy_score
from sklearn.dummy import DummyRegressor,DummyClassifier
from sklearn.compose import TransformedTargetRegressor
from sklearn.svm import LinearSVC,SVR
from sklearn.naive_bayes import MultinomialNB,BernoulliNB,ComplementNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis,QuadraticDiscriminantAnalysis
from sklearn.multioutput import MultiOutputRegressor,MultiOutputClassifier
from sklearn.tree import DecisionTreeRegressor
import statsmodels.api as sm

def main():
    x=np.arange(8,dtype=float).reshape(-1,1)
    y=2*x[:,0]+3
    dev=np.array([[.5],[2.5],[4.5],[6.5]])
    answer=2*dev[:,0]+3
    design=np.column_stack([np.ones(8),x[:,0]])
    coef=np.linalg.lstsq(design,y,rcond=None)[0]
    gradient=np.zeros(2)
    for _ in range(10_000):
        gradient-=.01*(2/len(y))*design.T@(design@gradient-y)
    assert np.allclose(coef,[3,2]) and np.allclose(gradient,coef,atol=1e-5)
    print("OLS and gradient coefficients",np.round(coef,5).tolist(),np.round(gradient,5).tolist())
    inference=sm.OLS(y+np.array([.2,-.1,.3,-.4,.2,.1,-.2,.3]),design).fit()
    print("noisy OLS coefficient intervals",np.round(inference.conf_int(),3).tolist())
    for name,est in [("ridge",Ridge()),("lasso",Lasso(max_iter=10000)),("elastic",ElasticNet(max_iter=10000))]:
        search=GridSearchCV(make_pipeline(StandardScaler(),est),{type(est).__name__.lower()+"__alpha":[.01,.1,1]},cv=KFold(4),scoring="neg_mean_absolute_error")
        search.fit(x,y)
        print(name,"training-selected alpha",search.best_params_,"development MAE",round(mean_absolute_error(answer,search.predict(dev)),4))
    contaminated=y.copy();contaminated[-1]=80
    for name,est in [("OLS",LinearRegression()),("Huber",HuberRegressor()),("RANSAC",RANSACRegressor(random_state=7)),("median",QuantileRegressor(quantile=.5,alpha=0,solver="highs"))]:
        model=make_pipeline(StandardScaler(),est).fit(x,contaminated)
        print(name,"outlier-case development MAE",round(mean_absolute_error(answer,model.predict(dev)),3))
    for name,est in [("Poisson",PoissonRegressor(alpha=.1,max_iter=1000)),("Gamma",GammaRegressor(alpha=.1,max_iter=1000)),("Tweedie1.5",TweedieRegressor(power=1.5,alpha=.1,max_iter=1000))]:
        est.fit(x,y)
        print(name,"development MAE",round(mean_absolute_error(answer,est.predict(dev)),3))
    negative_binomial=sm.GLM(y,design,family=sm.families.NegativeBinomial(alpha=1)).fit()
    print("fixed-alpha NB development MAE",round(mean_absolute_error(answer,negative_binomial.predict(sm.add_constant(dev))),3))
    outputs=np.column_stack([y,y+10])
    multi=MultiOutputRegressor(LinearRegression()).fit(x,outputs)
    print("multi-output prediction",multi.predict([[2.5]]).round(3).tolist())
    prices=np.expm1(.2*x[:,0]+2)
    actual=np.expm1(.2*dev[:,0]+2)
    original=LinearRegression().fit(x,prices)
    transformed=TransformedTargetRegressor(regressor=LinearRegression(),func=np.log1p,inverse_func=np.expm1).fit(x,prices)
    print("original/log target SEK MAE",round(mean_absolute_error(actual,original.predict(dev)),4),round(mean_absolute_error(actual,transformed.predict(dev)),4))
    labels=(x[:,0]>=4).astype(int)
    baseline_reg=DummyRegressor(strategy='mean').fit(x,y)
    baseline_class=DummyClassifier(strategy='most_frequent').fit(x,labels)
    print('baseline regression MAE',mean_absolute_error(answer,baseline_reg.predict(dev)))
    print('baseline classification accuracy',accuracy_score((dev[:,0]>=4).astype(int),baseline_class.predict(dev)))
    for est in [LogisticRegression(),Perceptron(random_state=7),LinearSVC(random_state=7),LinearDiscriminantAnalysis(),QuadraticDiscriminantAnalysis()]:
        fitted=make_pipeline(StandardScaler(),est).fit(x,labels)
        print(type(est).__name__,fitted.predict(dev).tolist())
    vector=CountVectorizer().fit(["red parcel","blue parcel","red box","blue box"])
    text=vector.transform(["red parcel","blue parcel","red box","blue box"])
    categories=np.array([1,0,1,0])
    for est in [MultinomialNB(alpha=1),BernoulliNB(alpha=1),ComplementNB(alpha=1)]:
        est.fit(text,categories)
        print(type(est).__name__,est.predict(vector.transform(["red crate","blue crate"])).tolist())
    print("Euclidean/Manhattan",float(np.linalg.norm([3,4])),int(np.abs([3,4]).sum()))
    for criterion in ["squared_error","absolute_error"]:
        tree=DecisionTreeRegressor(criterion=criterion,max_depth=2,random_state=7).fit(x,y)
        print("tree",criterion,"leaves",tree.get_n_leaves())
    reg=make_pipeline(StandardScaler(),SVR(C=10,epsilon=.1)).fit(x,y)
    print("SVR development MAE",round(mean_absolute_error(answer,reg.predict(dev)),3))
    # These shapes encode different contracts.
    print("ordinal",np.array([1,3,5]).shape,"multilabel",np.array([[1,0],[1,1],[0,1]]).shape,"sequence",np.array([[1,2,3]]).shape)
    print("PASS declared candidates, training-only selection, common development comparisons")
if __name__=="__main__":
    main()
