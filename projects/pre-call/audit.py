"""Independent audit fixtures accompanying the classical project."""
import json
from pathlib import Path
import numpy as np
from sklearn.metrics import auc, average_precision_score, precision_recall_curve, r2_score

ROOT=Path(__file__).resolve().parent

def main():
    error_a,error_b=1/5,3/5
    raw=(1+3)/(5+5)
    weighted=.9*error_a+.1*error_b
    assert raw==.4 and abs(weighted-.24)<1e-12
    # Fixed independent evaluation cases. Development routing policy was frozen as
    # automate confidence >= .8, rank review by descending risk then stable ID.
    cases=[dict(id=f'C{i:02}',confidence=.9 if i<8 else .6,risk=.5,
                automated_error=i==0,review_error=i==8) for i in range(12)]
    automated=[r for r in cases if r['confidence']>=.8]
    queue=sorted([r for r in cases if r['confidence']<.8],key=lambda r:(-r['risk'],r['id']))
    reviewed=queue[:3]
    assert len(automated)==8 and sum(r['automated_error'] for r in automated)==1
    assert len(reviewed)==3 and reviewed[0]['id']=='C08'
    assert len(automated)+len(reviewed)==11
    errors=sum(r['automated_error'] for r in automated)+sum(r['review_error'] for r in reviewed)
    assert errors==2 and len(queue[3:])==1
    assert len(queue[:0])==0 and len(queue[:99])==4
    observed=['known']*3+['pending']*2+['unobserved']*15
    assert {s:observed.count(s) for s in set(observed)}==dict(known=3,pending=2,unobserved=15)
    # Instructor-generated complete world, unavailable to the ordinary inspection log.
    world=np.array([i%4==0 for i in range(20)])
    audit=np.random.default_rng(1581).choice(20,5,replace=False)
    audit_errors=int(world[audit].sum())
    # AP is step integration. The trapezoid convention gives another answer.
    y=[1,0,1,0]
    scores=[.9,.8,.7,.1]
    precision,recall,_=precision_recall_curve(y,scores)
    ap=average_precision_score(y,scores)
    trapezoid=auc(recall,precision)
    assert abs(ap-trapezoid)>1e-6
    with np.errstate(divide='ignore',invalid='ignore'):
        constant_r2=r2_score([2,2],[1,1],force_finite=False)
    assert np.isneginf(constant_r2)
    result=dict(status='passed',weighted_error=dict(group_denominators=[5,5],errors=[1,3],sample_error=raw,
        target_mix=[.9,.1],weighted_error=weighted,weighted_denominator=1.0,
        assumptions='representative sampling within each group and correct target mix'),
        review=dict(total=12,automated=8,automated_errors=1,resolved=11,resolved_errors=2,pending=1,
            pending_ids=[r['id'] for r in queue[3:]],tie_rule='descending risk then ascending stable ID',capacity=3),
        selective=dict(known=3,pending=2,unobserved=15,overall_miss_rate=None,
            independent_audit_ids=audit.tolist(),audit_size=5,audit_errors=audit_errors,
            audit_estimate=audit_errors/5,scope='simple random inspection of 5 of 20 synthetic parcels'),
        metric_edges=dict(average_precision=float(ap),trapezoidal_pr_area=float(trapezoid),
            constant_target_r2='negative infinity',r2_force_finite=False))
    (ROOT/'evidence/audit-report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
