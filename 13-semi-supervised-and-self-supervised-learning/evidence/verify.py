from pathlib import Path
import math,json
import numpy as np
from sklearn.semi_supervised import LabelSpreading
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,observed,expected,tol=1e-6):
    if isinstance(expected,(str,list)) and (isinstance(expected,str) or expected and isinstance(expected[0],str)):assert observed==expected,(id,observed,expected)
    else:assert np.allclose(observed,expected,rtol=tol,atol=tol),(id,observed,expected)
    checks.append(dict(id=id,case=name,observed=observed,expected=expected,status='passed'))
model=LabelSpreading(kernel='rbf',gamma=1).fit([[0.],[.1],[9.9],[10.]],[0,-1,-1,1])
for points in [[.3,9.7],[.4,9.6]]:check('13.1',str(points),model.predict(np.array(points).reshape(-1,1)).tolist(),[0,1])
for points,e in [([0,.2,.3,10],2),([0,4,6,10],0)]:
    gaps=np.diff(points);check('13.1.1',str(points),int(np.argmax(gaps)),e)
for cut,e in [(.96,[]),(.8,[0,2])]:
    selected=[i for i,p in enumerate([[.95,.05],[.6,.4],[.1,.9]]) if max(p)>=cut];assert selected==e;checks.append(dict(id='13.1.2',case=str(cut),observed=selected,status='passed'))
for weak,strong,e in [(.95,.9,[.0025,1]),(.6,.8,[.04,0])]:check('13.1.3',str(strong),[(weak-strong)**2,int(weak>=.9)],e)
X=np.array([[0.],[1.]]);y=np.array([0.,1.]);base=LinearRegression().fit(X,y);teacher=KNeighborsRegressor(n_neighbors=1).fit(X,y);u=np.array([[2.],[3.]]);aug=LinearRegression().fit(np.vstack([X,u]),np.r_[y,teacher.predict(u)])
for x,e in [(5,[5.,1.8]),(6,[6.,2.1])]:check('13.1.4',str(x),[float(m.predict([[x]])[0]) for m in [base,aug]],e)
for sequence,e in [(['pack','ship','deliver','receive'],3),(['wash','dry','fold'],2)]:check('13.2',str(sequence),len(list(zip(sequence[:-1],sequence[1:]))),e)
for cell,e in [((1,0),3),((1,1),4)]:check('13.2.1',str(cell),[[1,2],[3,4]][cell[0]][cell[1]],e)
for pos,e in [(0,[.5,math.log(2)]),(2,[.880797,.126928])]:
    p=math.exp(pos)/(math.exp(pos)+1);check('13.2.2',str(pos),[p,-math.log(p)],e)
head=LinearRegression().fit([[0,0],[1,0],[0,1],[1,1]],[0,1,1,2])
for x,e in [([1,2],3),([2,2],4)]:check('13.2.3',str(x),float(head.predict([x])[0]),e)
for scores,e in [({'A':.9,'B':.8,'C':.49},'C'),({'A':.5,'B':.8,'C':.2},'A')]:check('13.3',str(scores),min(scores,key=lambda k:abs(scores[k]-.5)),e)
for stream,e in [([0.,10.,10.,10.],55/12),([10.,10.],5)]:
    mean=0.;errors=[]
    for i,y in enumerate(stream):errors.append(abs(y-mean));mean+=(y-mean)/(i+1)
    check('13.3.1',str(stream),sum(errors)/len(errors),e)
for clients,e in [([(2,1),(6,5)],[4,3]),([(2,1),(2,3)],[2,2])]:check('13.3.2',str(clients),[sum(n*m for n,m in clients)/sum(n for n,m in clients),sum(m for n,m in clients)/len(clients)],e)
def fit(rows):
    w=0.
    for x,y in rows:w-=.1*2*(w*x-y)*x
    return w
check('13.3.3','same optimum',[fit([(1,1),(2,2)]),fit([(2,2),(1,1)])],[.84,.84]);check('13.3.3','noisy target',[fit([(1,1),(2,3)]),fit([(2,3),(1,1)])],[1.24,1.16])
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'task/retry calculations')
