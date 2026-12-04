"""Explicit metric contracts for binary decisions, probabilities and regression."""
from math import inf,isfinite,log,sqrt
import json


def pairs(truth, values):
    if len(truth)!=len(values) or not truth:
        raise ValueError('equal nonempty vectors are required')
    return list(zip(truth,values))


def ratio(top,bottom):
    return top/bottom if bottom else None


def classification(truth,predicted):
    rows=pairs(truth,predicted)
    if any(y not in [0,1] or p not in [0,1] for y,p in rows):
        raise ValueError('binary labels zero and one are required')
    tp=sum(y==1 and p==1 for y,p in rows)
    fp=sum(y==0 and p==1 for y,p in rows)
    fn=sum(y==1 and p==0 for y,p in rows)
    tn=sum(y==0 and p==0 for y,p in rows)
    n=len(rows)
    tpr,tnr=ratio(tp,tp+fn),ratio(tn,tn+fp)
    agreement=(tp+tn)/n
    expected=((tp+fn)*(tp+fp)+(tn+fp)*(tn+fn))/(n*n)
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,accuracy=agreement,
                balanced_accuracy=(tpr+tnr)/2 if tpr is not None and tnr is not None else None,
                precision=ratio(tp,tp+fp),recall=tpr,specificity=tnr,
                f1=ratio(2*tp,2*tp+fp+fn),
                mcc=ratio(tp*tn-fp*fn,sqrt((tp+fp)*(tp+fn)*(tn+fp)*(tn+fn))),
                kappa=ratio(agreement-expected,1-expected))


def probability_metrics(truth,probability):
    rows=pairs(truth,probability)
    if any(y not in [0,1] or not isfinite(p) or not 0<=p<=1 for y,p in rows):
        raise ValueError('binary labels and probabilities in [0,1] are required')
    positives=sum(truth);negatives=len(rows)-positives
    losses=[-log(p if y else 1-p) if (p if y else 1-p)>0 else inf for y,p in rows]
    brier=sum((p-y)**2 for y,p in rows)/len(rows)
    positive_scores=[p for y,p in rows if y]
    negative_scores=[p for y,p in rows if not y]
    wins=sum((a>b)+.5*(a==b) for a in positive_scores for b in negative_scores)
    auc=ratio(wins,positives*negatives)
    curve=[dict(threshold=None,tpr=0. if positives else None,fpr=0. if negatives else None,
                precision=None,recall=0. if positives else None)]
    ap,previous_recall=0.,0.
    for threshold in sorted(set(probability),reverse=True):
        selected=[(y,p) for y,p in rows if p>=threshold]
        tp=sum(y for y,p in selected);fp=len(selected)-tp
        recall=ratio(tp,positives);precision=tp/len(selected)
        if recall is not None:
            ap+=precision*(recall-previous_recall)
            previous_recall=recall
        curve.append(dict(threshold=threshold,tpr=recall,fpr=ratio(fp,negatives),
                          precision=precision,recall=recall))
    pr_points=[(0.,1.)]+[(row['recall'],row['precision']) for row in curve[1:]]
    pr_area=sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(pr_points,pr_points[1:])) if positives else None
    return dict(brier=brier,log_loss=sum(losses)/len(rows),roc_auc=auc,pr_auc_trapezoid=pr_area,
                average_precision=ap if positives else None,threshold_curve=curve)


def regression(truth,predicted,features):
    rows=pairs(truth,predicted)
    if any(not isfinite(y) or not isfinite(p) for y,p in rows):
        raise ValueError('finite targets and predictions are required')
    if type(features) is not int or features<0:
        raise ValueError('features must be a nonnegative integer')
    residuals=[p-y for y,p in rows]
    mae=sum(abs(e) for e in residuals)/len(rows)
    squared=sum(e*e for e in residuals)
    mse=squared/len(rows)
    mean=sum(truth)/len(rows)
    baseline=sum((y-mean)**2 for y in truth)
    r2=1-squared/baseline if baseline else None
    adjusted=1-(1-r2)*(len(rows)-1)/(len(rows)-features-1) if r2 is not None and len(rows)>features+1 else None
    mape=sum(abs((p-y)/y) for y,p in rows)/len(rows) if all(y!=0 for y in truth) else None
    return dict(residuals=residuals,mae=mae,mse=mse,rmse=sqrt(mse),r2=r2,
                adjusted_r2=adjusted,mape_fraction=mape)


if __name__=='__main__':
    c=classification([0,0,1,1],[0,1,1,0])
    assert c['accuracy']==.5 and c['mcc']==0 and c['kappa']==0
    p=probability_metrics([0,0,1,1],[.1,.4,.35,.8])
    assert p['roc_auc']==.75 and abs(p['average_precision']-5/6)<1e-12
    r=regression([1.,2.,3.,4.],[1.,2.,2.,5.],1)
    assert r['mae']==.5 and r['mse']==.5 and abs(r['r2']-.6)<1e-12
    print(json.dumps(dict(classification=c,probability=p,regression=r),indent=2))
