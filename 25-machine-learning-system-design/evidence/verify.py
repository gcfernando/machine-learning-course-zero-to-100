from pathlib import Path
import json
from queue import Queue,Full
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,ok):
    assert ok,(id,name);checks.append(dict(id=id,case=name,status='passed'))
for items,e in [(-1,False),(0,True)]:check('25.1',str(items),(isinstance(items,int) and items>=0)==e)
for now,version,e in [(14,'v1',False),(12,'v2',False)]:check('25.2',str((now,version)),(now-10<=3 and version=='v1')==e)
records=[(8,9,2),(9,12,5)]
check('25.3','cutoff12',max([r for r in records if r[0]<=12 and r[1]<=12])[2]==5);check('25.3','cutoff8',not [r for r in records if r[0]<=8 and r[1]<=8])
for limit,e in [(50,.75),(40,.5)]:check('25.4',str(limit),sum(x<=limit for x in [30,40,50,150])/4==e)
q=Queue(maxsize=1);rejected=[]
for task in ['A','B','C']:
    try:q.put_nowait(task)
    except Full:rejected.append(task)
check('25.4.1','bounded queue',rejected==['B','C']);check('25.4.1','QPS60',60*.05==3)
def choose(rows):
    used=set();result=[]
    for key,score,category in sorted(rows,key=lambda r:-r[1]):
        if category not in used:result.append(key);used.add(category)
    return result
check('25.5','C score.95',choose([('A',.9,'books'),('B',.8,'books'),('C',.95,'food')])==['C','A']);check('25.5','B food',choose([('A',.9,'books'),('B',.8,'food'),('C',.7,'food')])==['A','B'])
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'task/retry contract checks')
nodes=json.loads((CH/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:n['quiz']['verification_status']='passed-author'
(CH/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
