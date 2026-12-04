"""Frozen four-cohort model supporting activity. Run after contract.py."""
import hashlib
import json
from pathlib import Path
import platform
import numpy as np
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, confusion_matrix, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
# Declared before opening final outcomes. Utility uses synthetic points.
PLAN = dict(classifier='logistic regression', C=1.0, solver='lbfgs', max_iter=1000,
    calibration='logistic score calibration C=1.0', thresholds=[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9],
    true_positive_gain=5, false_positive_cost=2, false_negative_cost=1,
    tie_rule='first threshold in ascending order', bootstrap_seed=3921, bootstrap_repetitions=2000)

def features(rows):
    return np.array([[np.nan if r['prior_contacts'] is None else r['prior_contacts'], r['channel']] for r in rows], dtype=object)

def labels(rows):
    return np.array([r['subscribed_within_7d'] for r in rows])

def utility(y, decisions):
    return np.where(decisions, np.where(y == 1, 5, -2), np.where(y == 1, -1, 0))

def metrics(y, probability, threshold):
    decisions = probability >= threshold
    tn,fp,fn,tp = confusion_matrix(y, decisions, labels=[0,1]).ravel()
    return dict(calls=len(y), positives=int(y.sum()), confusion=dict(tn=int(tn),fp=int(fp),fn=int(fn),tp=int(tp)),
        roc_auc=float(roc_auc_score(y,probability)), average_precision=float(average_precision_score(y,probability)),
        brier=float(brier_score_loss(y,probability)), utility_total=float(utility(y,decisions).sum()),
        utility_per_call=float(utility(y,decisions).mean()))

def main():
    rows = json.loads((ROOT/'data/clean.json').read_text())
    cohorts = [[r for r in rows if r['customer_id'].startswith(f'customer-{c}-')] for c in range(4)]
    train,calibration,policy = cohorts[:3]
    pipeline = make_pipeline(ColumnTransformer([
        ('contacts',make_pipeline(SimpleImputer(strategy='median'),StandardScaler()),[0]),
        ('channel',OneHotEncoder(handle_unknown='ignore',sparse_output=False),[1])]),
        LogisticRegression(C=PLAN['C'],solver=PLAN['solver'],max_iter=PLAN['max_iter']))
    pipeline.fit(features(train),labels(train))
    calibrator = LogisticRegression(C=1.0,solver='lbfgs',max_iter=1000)
    calibrator.fit(pipeline.decision_function(features(calibration)).reshape(-1,1),labels(calibration))
    def probability(data):
        return calibrator.predict_proba(pipeline.decision_function(features(data)).reshape(-1,1))[:,1]
    policy_probability = probability(policy)
    totals = [float(utility(labels(policy),policy_probability >= t).sum()) for t in PLAN['thresholds']]
    threshold = PLAN['thresholds'][int(np.argmax(totals))]
    baseline_probability = float(labels(train).mean())
    baseline_totals = [float(utility(labels(policy),np.full(len(policy),baseline_probability) >= t).sum()) for t in PLAN['thresholds']]
    baseline_threshold = PLAN['thresholds'][int(np.argmax(baseline_totals))]
    # Export fitted numeric parameters before opening final outcomes.
    from service import predict
    preprocessing = pipeline[0]
    imputer, scaler = [step[1] for step in preprocessing.named_transformers_['contacts'].steps]
    artifact = dict(schema='pre-call-v1', version='pre-call-model-1',
        median=float(imputer.statistics_[0]), mean=float(scaler.mean_[0]), scale=float(scaler.scale_[0]),
        categories=preprocessing.named_transformers_['channel'].categories_[0].tolist(),
        coefficients=pipeline[1].coef_[0].tolist(), intercept=float(pipeline[1].intercept_[0]),
        calibration_coefficient=float(calibrator.coef_[0,0]), calibration_intercept=float(calibrator.intercept_[0]),
        threshold=threshold)
    output=ROOT/'evidence'
    output.mkdir(exist_ok=True)
    from portable_approval import verify_candidate
    artifact, portability = verify_candidate(artifact, output/'approved-model.json', output/'approved-digest.txt')
    digest = portability['approved_sha256']
    portability['environment'] = dict(python=platform.python_version(), numpy=np.__version__, sklearn=sklearn.__version__, platform=platform.platform())
    (output/'refit-portability.json').write_text(json.dumps(portability,indent=2)+'\n',encoding='utf-8')
    parity=[]
    for count in [None,0,1,3,6,9]:
        for channel in ['phone','email','unknown']:
            sample=dict(train[0],prior_contacts=count,channel=channel)
            actual=predict(artifact,dict(schema='pre-call-v1',prior_contacts=count,channel=channel))
            expected=float(probability([sample])[0])
            assert abs(actual['probability_subscribed']-expected)<1e-12
            parity.append(dict(prior_contacts=count,channel=channel,probability=expected))
    (output/'export-parity.json').write_text(json.dumps(dict(status='passed',artifact_sha256=digest,tolerance=1e-12,cases=parity),indent=2)+'\n')
    # Open final cohort after all decisions above are frozen.
    test = cohorts[3]
    y,p = labels(test),probability(test)
    baseline = np.full(len(test),baseline_probability)
    difference = utility(y,p >= threshold)-utility(y,baseline >= baseline_threshold)
    groups = sorted({r['customer_id'] for r in test})
    grouped = np.array([difference[[r['customer_id']==g for r in test]].mean() for g in groups])
    rng = np.random.default_rng(PLAN['bootstrap_seed'])
    bootstrap = rng.choice(grouped,(PLAN['bootstrap_repetitions'],len(groups)),replace=True).mean(axis=1)
    assert len(groups)==48
    replacement = float(pipeline[0].named_transformers_['contacts'][0].statistics_[0])
    assert replacement==float(np.nanmedian(features(train)[:,0].astype(float)))
    assert pipeline[0].transform(features([dict(test[0],channel='new',prior_contacts=None)])).shape[1]==pipeline[0].transform(features(train)).shape[1]
    report = dict(status='passed',scope='four-cohort model supporting activity',plan=PLAN,
        environment=dict(python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__),
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        input_sha256=hashlib.sha256((ROOT/'data/clean.json').read_bytes()).hexdigest(),
        fitting_rows=96,calibration_rows=96,policy_rows=96,final_rows=96,
        replacement=replacement,threshold=threshold,policy_utility_totals=totals,
        baseline_threshold=baseline_threshold,baseline_probability=baseline_probability,
        model=metrics(y,p,threshold),baseline=metrics(y,baseline,baseline_threshold),
        grouped_bootstrap=dict(groups=48,estimand='mean utility difference per call',interval_95_percentile=np.quantile(bootstrap,[.025,.975]).tolist(),observed=float(difference.mean())),
        checks=['training_only_preprocessing','separate_score_calibration','policy_only_threshold','unseen_category_width','customer_bootstrap'])
    output=ROOT/'evidence'
    output.mkdir(exist_ok=True)
    (output/'model-report.json').write_text(json.dumps(report,indent=2)+'\n')
    (output/'final-predictions.json').write_text(json.dumps([dict(call_id=r['call_id'],customer_id=r['customer_id'],probability=float(v),action=bool(v>=threshold)) for r,v in zip(test,p)],indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
