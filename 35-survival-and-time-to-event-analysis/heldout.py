"""Frozen training/held-out-machine survival comparison; CPU and original data."""
from pathlib import Path
import csv,hashlib,json,sys
from math import exp
import numpy as np
from scipy.optimize import minimize_scalar

ROOT=Path(__file__).resolve().parent

def km(times, events):
    """Right-continuous product limit; all observations enter at time zero."""
    times=np.asarray(times);events=np.asarray(events,bool)
    points=[];survival=1.
    for t in np.unique(times):
        risk=int(np.sum(times>=t));deaths=int(np.sum((times==t)&events))
        survival*=1-deaths/risk
        points.append((float(t),float(survival),risk,deaths))
    return points

def step_value(curve,time,left=False):
    eligible=[s for t,s,_,_ in curve if t<time or (not left and t==time)]
    return eligible[-1] if eligible else 1.

def check_support(censor_curve,time):
    if time>censor_curve[-1][0] or step_value(censor_curve,time)<=0:
        raise ValueError('horizon lacks positive training censoring support')

def contributions(times,events,survival,horizon,censor_curve):
    check_support(censor_curve,horizon)
    result=[]
    for time,event,p in zip(times,events,survival):
        if event and time<=horizon:
            g=step_value(censor_curve,time,left=True)
            if g<=0:raise ValueError('failure has no censoring support')
            value=p*p/g
        elif time>horizon:value=(1-p)**2/step_value(censor_curve,horizon)
        else:value=0.
        result.append(float(value))
    return np.array(result)

def brier_vectorized(times,events,survival,horizon,censor_curve):
    """Independent array implementation used to cross-check the record-wise formula."""
    times=np.asarray(times);events=np.asarray(events,bool);p=np.asarray(survival)
    failure=events&(times<=horizon);survived=times>horizon
    a=np.zeros(len(times));b=np.zeros(len(times))
    a[failure]=p[failure]**2/np.array([step_value(censor_curve,t,left=True) for t in times[failure]])
    b[survived]=(1-p[survived])**2/step_value(censor_curve,horizon)
    return float((a+b).sum()/len(times))

def concordance(times,events,risk):
    comparable=0;credit=0.;ties=0
    for i in range(len(times)):
        for j in range(len(times)):
            if events[i] and times[i]<times[j]:
                comparable+=1
                tie=abs(risk[i]-risk[j])<=1e-12
                ties+=int(tie)
                credit+=.5 if tie else float(risk[i]>risk[j])
    return dict(value=credit/comparable if comparable else None,credit=credit,comparable_pairs=comparable,tied_risk_pairs=ties)

def dynamic_auc(times,events,risk,horizon,censor_curve):
    cases=[i for i in range(len(times)) if events[i] and times[i]<=horizon]
    controls=[i for i in range(len(times)) if times[i]>horizon]
    numerator=0.;denominator=0.
    for i in cases:
        for j in controls:
            weight=1/step_value(censor_curve,times[i],left=True)/step_value(censor_curve,horizon)
            tie=abs(risk[i]-risk[j])<=1e-12
            numerator+=weight*(.5 if tie else float(risk[i]>risk[j]));denominator+=weight
    return dict(value=numerator/denominator if denominator else None,cases=len(cases),controls=len(controls),weighted_pair_denominator=denominator)

def generate(seed,prefix,n):
    rng=np.random.default_rng(seed);plan=rng.integers(0,2,n)
    failure=rng.exponential(1/(.12*np.exp(-.7*plan)))
    censor=rng.exponential(12,n)
    time=np.minimum(np.minimum(failure,censor),15.)
    event=(failure<=censor)&(failure<=15)
    return [dict(machine_id=f'{prefix}-{i:03}',entry=0.,time=float(t),event=bool(e),plan=int(x)) for i,(t,e,x) in enumerate(zip(time,event,plan))]

def main():
    output=ROOT/'heldout-evidence';output.mkdir(exist_ok=True)
    # Freeze this experiment before reading its held-out outcomes.
    train=generate(351,'train',120);test=generate(352,'evaluation',80)
    assert {r['machine_id'] for r in train}.isdisjoint(r['machine_id'] for r in test)
    time=np.array([r['time'] for r in train]);event=np.array([r['event'] for r in train]);x=np.array([r['plan'] for r in train]);failures=np.flatnonzero(event)
    assert len(set(time[event]))==int(event.sum())
    def nll(beta):
        return float(sum(np.logaddexp.reduce(beta*x[time>=time[i]])-beta*x[i] for i in failures))
    fit=minimize_scalar(nll,bounds=(-4,4),method='bounded');assert fit.success and abs(fit.x)<3.99
    beta=float(fit.x)
    censor_curve=km(time,~event);baseline_curve=km(time,event)
    # Breslow baseline hazard,with the exact training risk set at each failure.
    jumps=sorted((float(time[i]),float(1/np.exp(beta*x[time>=time[i]]).sum())) for i in failures)
    model=dict(version='heldout-survival-v1',beta=beta,baseline_jumps=jumps,training_km=baseline_curve,censor_km=censor_curve)
    payload=json.dumps(model,sort_keys=True).encode();(output/'frozen-model.json').write_bytes(payload)
    test_time=np.array([r['time'] for r in test]);test_event=np.array([r['event'] for r in test]);test_x=np.array([r['plan'] for r in test])
    report=dict(environment=sys.version,protocol=dict(train_seed=351,evaluation_seed=352,training_machines=120,evaluation_machines=80,horizons_days=[4.,8.],entry='all at zero',censoring='independent exponential mean12days plus administrative end15days',features='fixed plan known at entry',candidate_family='constant training Kaplan-Meier and one-coefficient Cox PH',selection='none;both declared before evaluation'),frozen_model_sha256=hashlib.sha256(payload).hexdigest(),training=dict(failures=int(event.sum()),censored=int((~event).sum()),cox_beta=beta,hazard_ratio=exp(beta),negative_log_likelihood=nll(beta)),evaluation=dict(failures=int(test_event.sum()),censored=int((~test_event).sum())),horizons=[])
    rng=np.random.default_rng(353)
    for horizon in [4.,8.]:
        check_support(censor_curve,horizon)
        h0=sum(jump for t,jump in jumps if t<=horizon)
        predictions={'Kaplan-Meier':np.repeat(step_value(baseline_curve,horizon),len(test)),'Cox':np.exp(-h0*np.exp(beta*test_x))}
        entry=dict(day=horizon,training_censor_survival=step_value(censor_curve,horizon),models={})
        for name,p in predictions.items():
            c=contributions(test_time,test_event,p,horizon,censor_curve)
            assert abs(float(c.mean())-brier_vectorized(test_time,test_event,p,horizon,censor_curve))<1e-12
            risk=1-p;calibration=[]
            for group in [0,1]:
                mask=test_x==group;curve=km(test_time[mask],test_event[mask]);observed=step_value(curve,horizon)
                calibration.append(dict(plan=group,machines=int(mask.sum()),predicted_survival=float(p[mask].mean()),observed_km_survival=observed))
            entry['models'][name]=dict(ipcw_brier=float(c.mean()),concordance=concordance(test_time,test_event,risk),horizon_auc=dynamic_auc(test_time,test_event,risk,horizon,censor_curve),calibration=calibration)
        differences=[]
        base_c=contributions(test_time,test_event,predictions['Kaplan-Meier'],horizon,censor_curve)
        cox_c=contributions(test_time,test_event,predictions['Cox'],horizon,censor_curve)
        for _ in range(500):
            indices=rng.integers(0,len(test),len(test));differences.append(float(np.mean((cox_c-base_c)[indices])))
        entry['cox_minus_baseline_brier']=float(np.mean(cox_c-base_c));entry['fixed_fit_machine_bootstrap_interval95']=np.quantile(differences,[.025,.975]).tolist()
        report['horizons'].append(entry)
    # Hand fixture independently predicts .05875 and perfect risk ordering.
    tiny_g=km([1.,2.,3.,4.],[False,True,False,False])
    hand=contributions([1.,2.,5.,6.],[True,False,True,False],[.2,.4,.7,.8],4.,tiny_g)
    assert np.allclose(hand,[.04,0.,.135,.06],atol=1e-12) and abs(hand.mean()-.05875)<1e-12
    task=contributions([1.,2.,5.,6.],[True,False,True,False],[.5,.4,.7,.8],4.,tiny_g)
    retry=contributions([1.,2.,5.,6.],[True,False,True,False],[.2,.4,.7,.6],4.,tiny_g)
    assert abs(task.mean()-.11125)<1e-12 and abs(retry.mean()-.10375)<1e-12
    assert concordance([1,2,5,6],[1,0,1,0],[.8,.6,.3,.2])['value']==1
    assert dynamic_auc([1,2,5,6],[1,0,1,0],[.8,.6,.3,.2],4,tiny_g)['value']==1
    try:check_support(censor_curve,16)
    except ValueError:pass
    else:raise AssertionError('unsupported horizon accepted')
    report['hand_fixture']=dict(training_censor_survival_at4=step_value(tiny_g,4),ipcw_contributions=hand.tolist(),original_evaluation_n=4,brier=float(hand.mean()),concordance=1.,horizon_auc=1.,unsupported_horizon_rejected=True)
    for name,rows in [('training',train),('evaluation',test)]:
        with (output/(name+'.csv')).open('w',newline='',encoding='utf-8') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    report['hand_fixture']['task_brier']=float(task.mean())
    report['hand_fixture']['retry_brier']=float(retry.mean())
    report['dataset_sha256']={name:hashlib.sha256((output/(name+'.csv')).read_bytes()).hexdigest() for name in ['training','evaluation']}
    report['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (output/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))

if __name__=='__main__':main()
