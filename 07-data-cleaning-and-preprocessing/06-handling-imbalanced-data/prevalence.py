"""Separate model fitting, probability calibration, policy choice and final scoring."""
from sklearn.dummy import DummyClassifier
from sklearn.metrics import brier_score_loss

def cohort(name,labels):
    return [(f"{name}-{i}",target) for i,target in enumerate(labels)]
train=cohort("fit",[1]*2+[0]*18)
calibration=cohort("calibrate",[0]*9+[1]+[0]*9+[1])
policy=cohort("choose",[0]*18+[1]*2)
test=cohort("final",[1]+[0]*19)
assert len({key for batch in (train,calibration,policy,test) for key,_ in batch})==80
resampled=train+[row for row in train if row[1]]*8

def fit_prior(rows):
    return DummyClassifier(strategy="prior").fit([[0]]*len(rows),[y for _,y in rows])
original=fit_prior(train)
changed=fit_prior(resampled)
raw=float(changed.predict_proba([[0]])[0,1])
# With just one score, calibration estimates a single empirical rate.
calibrated=sum(y for _,y in calibration)/len(calibration)
assert raw==.5 and calibrated==.1 and original.predict_proba([[0]])[0,1]==.1

def performance(rows,score,threshold):
    y=[value for _,value in rows]
    flags=[score>=threshold for _ in rows]
    alerts=sum(flags)
    tp=sum(flag and value for flag,value in zip(flags,y))
    fp=alerts-tp
    fn=sum(y)-tp
    return dict(n=len(y),positives=sum(y),alerts=alerts,precision=tp/alerts if alerts else None,
                recall=tp/sum(y) if sum(y) else None,brier=brier_score_loss(y,[score]*len(y)),
                cost=fp+5*fn)
# Candidate cutoffs and error costs were declared before opening the final cohort.
thresholds=[.05,.30]
chosen=min(thresholds,key=lambda t:performance(policy,calibrated,t)["cost"])
assert chosen==.30
print("Training prior",.1,"resampled prior",raw,"calibrated score",calibrated,"threshold",chosen)
for name,score in [("Original",.1),("Resampled",raw),("Calibrated",calibrated)]:
    result=performance(test,score,chosen)
    print(name,result)
    assert result["alerts"]==(20 if name=="Resampled" else 0)
