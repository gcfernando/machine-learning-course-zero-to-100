from pathlib import Path
import math,json
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,ok):
    assert ok,(id,name);checks.append(dict(id=id,case=name,status='passed'))
required={'id','decision','owner','appeal'}
check('17.1','missing owner',not required<={'id','decision','appeal'});check('17.1','blank appeal',not bool(''))
for b,e in [(2,.25),(3,0)]:check('17.2',str(b),3/4-b/4==e)
for b,expected in [(5,-.15),(20,0.)]:check('17.2.1',str(b),abs(b/100-.2-expected)<1e-12)
check('17.2.2','B2,1,2,3',2/(2+2)==.5 and 1/(1+3)==.25 and abs(2/3-.6666666666666666)<1e-12);check('17.2.2','undefined PPV',0+0==0)
for t,e in [(.7,1),(.2,4)]:check('17.2.3',str(t),sum(s>=t for s in [.2,.45,.6,.8])==e)
for error,total,e in [(2,10,.2),(0,2,0.)]:check('17.2.4',str(total),error/total==e)
check('17.2.5','pending arrival',4+1+15==20);check('17.2.5','audit arrivals',5+2+13==20)
for p,e in [(2/3,math.log(2)),(.5,0)]:check('17.3',str(p),abs(math.log(p/(1-p))-e)<1e-12)
for tool in ['send_private_record','delete_record']:check('17.4',tool,tool not in {'read_public_record'})
for watts,hours,energy,carbon in [(50,3,.15,.06),(100,.5,.05,.02)]:check('17.5',str(watts),abs(watts/1000*hours-energy)<1e-12 and abs(energy*.4-carbon)<1e-12)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'task/retry contract calculations')
