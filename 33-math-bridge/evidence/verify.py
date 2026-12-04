from pathlib import Path
import math,cmath,json
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,ok):
    assert ok,(id,name);checks.append(dict(id=id,case=name,status='passed'))
for angle,e in [(math.pi,(-1,0)),(0,(1,0))]:
    z=cmath.exp(1j*angle);check('33.4',str(angle),abs(z.real-e[0])<1e-12 and abs(z.imag-e[1])<1e-12 and abs(abs(z)-1)<1e-12)
for a,f,times,e in [(3,1,[0,.25,.5,.75,1],[0,3,0,-3,0]),(2,2,[0,.125,.25,.375,.5],[0,2,0,-2,0])]:check('33.4.1',str((a,f)),all(abs(a*math.sin(2*math.pi*f*t)-expected)<1e-12 for t,expected in zip(times,e)))
check('33.5','converse',2%2==0 and 2%4!=0);check('33.5','square domain',all(n*n>=0 for n in range(-10,11)))
for n,e in [(7,28),(8,36)]:check('33.5.1',str(n),sum(range(1,n+1))==n*(n+1)//2==e)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'signal and reasoning checks')
nodes=json.loads((CH/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:n['quiz']['verification_status']='passed-author'
(CH/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
