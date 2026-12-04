from pathlib import Path
import json,sys,subprocess,hashlib
from sklearn.metrics import cohen_kappa_score
import pandas as pd
CH=Path(__file__).resolve().parents[1]
checks=[]
def check(id,case,observed,expected):
    assert observed==expected,(id,case,observed,expected)
    checks.append(dict(id=id,case=case,observed=observed,expected=expected,status='passed'))
for capacity,scores,e in [(1,[('A',.2),('B',.8),('C',.5)],['B']),(2,[('A',.9),('B',.1),('C',.4)],['A','C'])]:check('5.1',str(capacity),[k for k,v in sorted(scores,key=lambda r:(-r[1],r[0]))[:capacity]],e)
for counts,cut,e in [({'A':1,'B':4,'C':5},5,['C']),({'A':2,'B':3,'C':6},3,['B','C'])]:check('5.1.1',str(cut),[k for k,v in counts.items() if v>=cut],e)
check('5.1.2','D',int(6>5+1),0);check('5.1.2','E',int(7>5+1),1)
for pred,e in [([0,0,1,0],[3,8]),([1,1,1,0],[3,2])]:
    truth=[0,1,1,0];correct=sum(y==p for y,p in zip(truth,pred));cost=sum(2*(y==0 and p==1)+8*(y==1 and p==0) for y,p in zip(truth,pred));check('5.1.3',str(pred),[correct,cost],e)
for limit,e in [(80,[120]),(40,[45,80,120])]:check('5.1.4',str(limit),[t for t in [30,45,80,120] if t>limit],e)
f={'prior_contacts':(8,9),'duration':(11,11),'late':(8,12)}
for limit,e in [(9,['prior_contacts']),(8,[])]:check('5.1.5',str(limit),[k for k,(event,arrival) in f.items() if event<=limit and arrival<=limit],e)
for ids,e in [(['A','B','C'],True),(['A','B','B'],False)]:check('5.2',str(ids),len(set(ids))==len(ids),e)
check('5.2.1','changed B',[r['items'] for r in [{'items':2},{'items':5}]],[2,5]);check('5.2.1','added C',[2,4,1],[2,4,1])
for raw in [b'id,items\nA,4\n',b'id,items\nA,2']:
    check('5.2.2',str(raw),hashlib.sha256(raw).digest()==hashlib.sha256(b'id,items\nA,2\n').digest(),False)
for b,e in [([0,0,1,1],1.),([1,1,0,0],-1.)]:check('5.2.3',str(b),cohen_kappa_score([0,0,1,1],b),e)
rows=[('A',2),('B',None),('C',-1),('A',2),('D',0)]
check('5.2.4','zero row',[len(rows),sum(v is None for k,v in rows),sum(v is not None and v<0 for k,v in rows),len(rows)-len({k for k,v in rows})],[5,1,1,1])
check('5.2.4','text value',isinstance('many',int),False)
for added in [{'email':'fictional','phone':'0'},{'warehouse_id':'W'}]:check('5.2.5',str(added),sorted(k for k in dict(order_id='A',items=2,**added) if k in {'order_id','items'}),['items','order_id'])
for prices,e in [([('p1',8,12,100),('p2',9,9,110)],'p2'),([('p1',10,12,100),('p2',9,9,110)],'p1')]:check('5.2.6',str(prices),max([r for r in prices if r[1]<=12 and r[2]<=12],key=lambda r:r[1])[0],e)
for b,e in [([1,0,1,0],[0,3]),([0,0,1,1],[])]:check('5.2.7',str(b),[i for i,(a,x) in enumerate(zip([0,0,1,1],b)) if a!=x],e)
orders=pd.DataFrame({'id':['D','E','F'],'store':['S2','S8','S8']});lookup=pd.DataFrame({'store':['S8','S8'],'name':['One','Two']})
check('5.2.8','unsafe join',len(orders.merge(lookup,on='store',how='left')),5)
try:orders.merge(lookup,on='store',how='left',validate='many_to_one')
except pd.errors.MergeError:check('5.2.8','checked conflict',True,True)
else:raise AssertionError('unsafe lookup accepted')
check('5.2.8','missing and unmatched',pd.DataFrame({'store':['S1','S9',None]}).merge(pd.DataFrame({'store':['S1'],'name':['North']}),on='store',how='left')['name'].isna().sum().item(),2)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print('PASS',len(checks),'task/retry calculations and expected failures')
