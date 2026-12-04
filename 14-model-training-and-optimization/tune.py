from pathlib import Path
import json
import numpy as np
from sklearn.experimental import enable_halving_search_cv
from sklearn.model_selection import GridSearchCV,RandomizedSearchCV,HalvingGridSearchCV,KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from scipy.stats import loguniform

def main():
    x=np.arange(20,dtype=float).reshape(-1,1)
    y=2*x[:,0]+3+np.array([.2,-.1,.3,-.4,.1]*4)
    development=np.array([[2.5],[6.5],[10.5],[14.5]])
    answers=2*development[:,0]+3
    cv=KFold(4)
    base=make_pipeline(StandardScaler(),Ridge())
    candidates=[
        ("grid",GridSearchCV(base,{"ridge__alpha":[.01,.1,1]},cv=cv,scoring="neg_mean_absolute_error")),
        ("random",RandomizedSearchCV(base,{"ridge__alpha":loguniform(.01,1)},n_iter=3,random_state=7,cv=cv,scoring="neg_mean_absolute_error")),
        ("halving",HalvingGridSearchCV(base,{"ridge__alpha":[.01,.1,1]},factor=2,min_resources=8,cv=cv,random_state=7,scoring="neg_mean_absolute_error"))
    ]
    report=[]
    for name,search in candidates:
        search.fit(x,y)
        row=dict(search=name,best_params=search.best_params_,training_cv_mae=-float(search.best_score_),development_mae=float(mean_absolute_error(answers,search.predict(development))),candidates=len(search.cv_results_["params"]))
        report.append(row)
        print(name,row["best_params"],round(row["development_mae"],5))
    output=Path(__file__).parent/"search-run.json"
    output.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("PASS search fits use training only; development rows assess declared procedures")
if __name__=="__main__":
    main()
