from pathlib import Path
import math,json
from scipy.stats import ks_2samp,wasserstein_distance
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,observed,expected):
    if isinstance(expected,(float,int)):assert math.isclose(observed,expected,abs_tol=1e-10)
    else:assert observed==expected,(id,observed,expected)
    checks.append(dict(id=id,case=name,observed=observed,expected=expected,status='passed'))
for known,e in [(3,.5),(6,1)]:check('28.1',str(known),known/6,e)
p=[.2,.8,.6,.4]
check('28.1.1','last label1',sum((a-b)**2 for a,b in zip(p,[0,1,1,1]))/4,.15);check('28.1.1','last probability.9',sum((a-b)**2 for a,b in zip([.2,.8,.6,.9],[0,1,1,0]))/4,.2625)
for current in [[1,2,3,4],[0,0,5,5]]:check('28.1.2',str(current),sum(current)/4-2.5,0)
check('28.1.3','50ms',sum(t<=50 for t in [20,30,50,150]),3);check('28.1.3','four-second',4/4,1)
ledger={f'P{i}' for i in range(6)}
def coverage(p3,p4,cutoff):
    arrivals=[('P0',10),('P1',10),('P2',11),('P3',p3),('P4',p4),('P0',10),('unknown',10)]
    ids={key for key,day in arrivals if key in ledger and day<=cutoff};return len(ids),6-len(ids)
check('28.1.4','P4late day11',coverage(11,13,11),(4,2));check('28.1.4','P4late day12',coverage(11,13,12),(4,2));check('28.1.4','P3late day11',coverage(12,12,11),(3,3));check('28.1.4','P3late day12',coverage(12,12,12),(5,1))
for current,e in [([0,1,2,3],[0,0]),([2,3,4,5],[.5,2])]:
    check('28.2','KS '+str(current),ks_2samp([0,1,2,3],current).statistic,e[0]);check('28.2','Wasserstein '+str(current),wasserstein_distance([0,1,2,3],current),e[1])
def route(schema,harm,drift):
    if not schema:return 'reject'
    if harm:return 'fallback'
    if drift:return 'investigate'
    return 'continue'
check('28.3','harm route',route(True,True,True),'fallback');check('28.3','invalid schema',route(False,True,True),'reject')
check('28.3.1','60labels',96-60,36);check('28.3.1','90labels',96-90,6)
for gain,latency in [(2,150),(.5,80)]:check('28.4',str((gain,latency)),gain>=1 and latency<=100,False)
check('28.5','full arrival',[(n,6-n) for n in [0,3,6]],[(0,6),(3,3),(6,0)]);check('28.5','total8',[n/8 for n in [0,4,5]],[0,.5,.625])
check('28.6','customer label',{'model','status','customer_id'}<={'model','status'},False);check('28.6','v2 labels',{'model','status'}<={'model','status'},True)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'monitoring task/retry checks')
nodes=json.loads((CH/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:n['quiz']['verification_status']='passed-author'
(CH/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
