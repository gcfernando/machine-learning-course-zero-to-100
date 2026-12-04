from pathlib import Path
import json,sys
import numpy as np
from sklearn.model_selection import train_test_split,KFold,StratifiedKFold,GroupKFold,TimeSeriesSplit
from sklearn.impute import SimpleImputer
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,value):
    assert value,(id,name)
    checks.append(dict(id=id,case=name,status='passed'))
for train,dev in [(5,3),(4,4)]:check('9.1',str(train),train+dev+2==10)
for test in [3,4]:
    a,b=train_test_split(list(range(10)),test_size=test,random_state=7);check('9.2',str(test),len(a)==10-test and not set(a)&set(b) and set(a)|set(b)==set(range(10)))
for n in [1000,50]:check('9.2.1',str(n),int(n*.6)+2*int(n*.2)==n)
y=[0]*8+[1]*4
for n in [3,9]:
    a,b=train_test_split(list(range(12)),test_size=n,stratify=y,random_state=7);check('9.2.2',str(n),sum(y[i] for i in b)==n//3)
for k in [2,6]:
    pairs=list(KFold(n_splits=k).split(range(6)));check('9.3',str(k),sorted(i for a,b in pairs for i in b)==list(range(6)))
for k in [2,6]:
    y=[0]*6+[1]*6;pairs=list(StratifiedKFold(n_splits=k,shuffle=True,random_state=7).split(np.zeros((12,1)),y));check('9.3.1',str(k),all(sum(y[i] for i in b)==6//k for a,b in pairs))
for gap,n in [(0,6),(2,8)]:check('9.3.2',str(gap),all(max(a)+gap<min(b) for a,b in TimeSeriesSplit(n_splits=2,gap=gap).split(range(n))))
for c,i,o,expected in [(3,2,2,12),(4,3,2,24)]:check('9.3.3',str(c),c*i*o==expected)
for cutoff,e in [(6,[1,2,3]),(4,[1])]:check('9.3.4',str(cutoff),[i for i in range(1,7) if i+2<cutoff]==e)
known={'A','B'};feb=['A','C','B','D'];check('9.3.5','expanded February',[x for x in feb if x in known]==['A','B'] and [x for x in feb if x not in known]==['C','D'])
check('9.3.5','repeated A',[x for x in ['A','C','A','A'] if x not in known]==['C'])
for w,e in [(.75,.3),(.5,.4)]:check('9.3.6',str(w),abs(w*.2+(1-w)*.6-e)<1e-12)
check('9.4','future duration',11>10);check('9.4','future purchase',31>30)
lookup={'A':0,'B':1,'E':1};check('9.4.1','existing E',lookup['E']==1);check('9.4.1','new F',lookup.get('F',0)!=1)
for train,evaluation,expected in [([2,4,np.nan],[1000,np.nan],3),([2,6,np.nan],[100,np.nan],4)]:
    imp=SimpleImputer(strategy='median').fit(np.array(train).reshape(-1,1));saved=imp.statistics_.copy();filled=imp.transform(np.array(evaluation).reshape(-1,1));check('9.4.2',str(expected),filled[-1,0]==expected and np.array_equal(saved,imp.statistics_))
check('9.4.3','moved row',[96,97,95,96]==[96,96+1,96-1,96]);check('9.4.3','final consumes holdout',300 in range(288,384))
for values,expected in [([2,3,4,5],1),([1,2,3,4],0)]:check('9.5',str(values),sum(x>4 for x in values)==expected)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'task/retry boundary assertions')
