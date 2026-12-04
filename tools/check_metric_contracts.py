"""Independent library comparisons and changed cases for metric-contract-lab.py."""
from itertools import product
import json
from math import isclose,isinf,sqrt
from pathlib import Path
import runpy
import warnings
from sklearn import metrics

ROOT=Path(__file__).resolve().parents[1]
api=runpy.run_path(str(ROOT/'15-model-evaluation-selection-and-comparison/metric-contract-lab.py'))
classify,probability,regression=api['classification'],api['probability_metrics'],api['regression']
classification_cases=0
for truth in product([0,1],repeat=4):
    for prediction in product([0,1],repeat=4):
        truth,prediction=list(truth),list(prediction)
        result=classify(truth,prediction)
        references=dict(accuracy=lambda:metrics.accuracy_score(truth,prediction),
                        balanced_accuracy=lambda:metrics.balanced_accuracy_score(truth,prediction),
                        precision=lambda:metrics.precision_score(truth,prediction,zero_division=0),
                        recall=lambda:metrics.recall_score(truth,prediction,zero_division=0),
                        specificity=lambda:metrics.recall_score(truth,prediction,pos_label=0,zero_division=0),
                        f1=lambda:metrics.f1_score(truth,prediction,zero_division=0),
                        mcc=lambda:metrics.matthews_corrcoef(truth,prediction),
                        kappa=lambda:metrics.cohen_kappa_score(truth,prediction))
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            for name,reference in references.items():
                if result[name] is not None:
                    assert isclose(result[name],reference(),abs_tol=1e-12),(truth,prediction,name)
        classification_cases+=1

score_cases=0
truth=[0,0,1,1]
for scores in product([.2,.5,.8],repeat=4):
    scores=list(scores);result=probability(truth,scores)
    precision,recall,_=metrics.precision_recall_curve(truth,scores)
    references=dict(brier=metrics.brier_score_loss(truth,scores),log_loss=metrics.log_loss(truth,scores),
                    roc_auc=metrics.roc_auc_score(truth,scores),average_precision=metrics.average_precision_score(truth,scores),
                    pr_auc_trapezoid=metrics.auc(recall,precision))
    for name,value in references.items():assert isclose(result[name],value,abs_tol=1e-12),(scores,name)
    score_cases+=1

changed=classify(truth,[0,0,1,0])
assert changed['accuracy']==.75 and changed['specificity']==1 and changed['precision']==1
assert isclose(changed['f1'],2/3) and isclose(changed['mcc'],2/sqrt(12)) and changed['kappa']==.5
assert classify([0,0],[0,0])['recall'] is None
assert probability([0,1],[.5,.5])['average_precision']==.5
assert isinf(probability([0,1],[.5,0])['log_loss'])
assert probability([0,0],[.1,.2])['average_precision'] is None
assert probability([1,1],[.1,.2])['roc_auc'] is None

regression_cases=0
for truth,prediction,features in [([1.,2.,3.,4.],[1.,2.,2.,5.],1),([1.,2.,3.,4.],[2.,3.,4.,5.],1),([1.,2.,3.,4.],[1.,2.,3.,4.],1),([3.,3.],[2.,3.],1),([0.,1.,2.],[1.,1.,2.],1)]:
    result=regression(truth,prediction,features)
    assert isclose(result['mae'],metrics.mean_absolute_error(truth,prediction))
    assert isclose(result['mse'],metrics.mean_squared_error(truth,prediction))
    assert isclose(result['rmse'],metrics.root_mean_squared_error(truth,prediction))
    if result['r2'] is not None:assert isclose(result['r2'],metrics.r2_score(truth,prediction),abs_tol=1e-12)
    if result['mape_fraction'] is not None:assert isclose(result['mape_fraction'],metrics.mean_absolute_percentage_error(truth,prediction))
    regression_cases+=1
assert regression([3.,3.],[2.,3.],1)['r2'] is None
assert regression([0.,1.],[0.,1.],0)['mape_fraction'] is None
assert regression([1.,2.],[1.,2.],1)['adjusted_r2'] is None

invalid=[(classify,([],[])),(classify,([0],[0,1])),(classify,([2],[1])),
         (probability,([0],[-.1])),(probability,([1],[float('nan')])),
         (regression,([1.],[float('inf')],0)),(regression,([1.,2.],[1.,2.],-1))]
for function,args in invalid:
    try:function(*args)
    except ValueError:pass
    else:raise AssertionError(('invalid input accepted',function.__name__,args))
assert classify([0,1],[0,1])['accuracy']==1
print(json.dumps(dict(status='passed',classification_pairs=classification_cases,tied_score_vectors=score_cases,
                      regression_cases=regression_cases,invalid_cases=len(invalid),valid_recovery=True),indent=2))
