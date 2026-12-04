from pathlib import Path
import json,math
CH=Path(__file__).resolve().parents[1];checks=[]
def check(id,name,observed,expected):
    if isinstance(expected,(int,float)):assert math.isclose(observed,expected,rel_tol=1e-10,abs_tol=1e-10),(id,observed,expected)
    else:assert observed==expected,(id,observed,expected)
    checks.append(dict(id=id,case=name,observed=observed,expected=expected,status='passed'))
for chunks,e in [([[1],[2,3,4,5]],3),([[1,2,3],[4,5,6]],3.5)]:check('29.1',str(chunks),sum(map(sum,chunks))/sum(map(len,chunks)),e)
for parts,e in [([(2,1),(6,5)],4),([(2,1),(2,3)],2)]:check('29.2',str(parts),sum(n*g for n,g in parts)/sum(n for n,g in parts),e)
for n,workers,e in [(2000,4,2000),(1000,2,2000)]:check('29.2.1',str((n,workers)),n*4/workers,e)
check('29.2.2','new gradients',[sum(x)/2 for x in zip([1,2],[5,6])],[3,4]);check('29.2.2','mismatched width',len({len(x) for x in [[1,2],[3]]}),2)
for scores,e in [([.9,.8,.8],'A'),([.8,.8,.8],'A')]:check('29.2.3',str(scores),sorted(zip(['A','B','C'],scores),key=lambda r:(-r[1],r[0]))[0][0],e)
for rate,g,e in [(.1,4,.2),(.2,2.5,0)]:check('29.2.4',str((rate,g)),1-2*rate*g,e)
for b,t,e in [(4,.04,100),(8,.08,100)]:check('29.3',str((b,t)),b/t,e)
check('29.4','2000results',2*1800/3600/2000,.0005);check('29.4','price3',3*1200/3600/1000,.001)
(CH/'evidence/quiz-runs.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print('PASS',len(checks),'task/retry calculations')
nodes=json.loads((CH/'evidence/nodes.json').read_text(encoding='utf-8'))
for n in nodes:n['quiz']['verification_status']='passed-author'
(CH/'evidence/nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
