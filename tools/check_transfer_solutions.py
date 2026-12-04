"""Replay changed-input workshop questions independently of the worked-case checker."""
from contextlib import redirect_stdout
from fractions import Fraction as F
import hashlib
import io
import json
from math import isclose
from pathlib import Path
import re
import tempfile

root=Path(__file__).resolve().parents[1]
source=(root/"docs/subject-transfer-workshop.md").read_text(encoding="utf-8")
chunks=re.split(r"<!-- transfer-case: (K\d+) -->",source)
env={}
for key,section in zip(chunks[1::2],chunks[2::2]):
    env[key]={}
    code=re.search(r"^```python\n(.*?)\n```",section,re.M|re.S)[1]
    with redirect_stdout(io.StringIO()):
        exec(compile(code,key,"exec"),env[key])

assert [4.5*w for w in [1,2,3]]==[4.5,9,13.5] and 4.5*6==27
assert [env["K5"]["ratio"](x,2) for x in [F(19,10),F(21,10)]]==[F(39,10),F(41,10)]
errors=[abs(env["K9"]["predict"](.2,k)-.2) for k in [1,3]]
assert isclose(errors[0],.2) and isclose(errors[1],22/15)
assert sum([1,5,9])/3==5 and abs(100-5)==95 and sum([1,5,9,100])/4==28.75
assert env["K15"]["features"]([2,2,-2,-2])==(0,2,1)
a,b,c=[1,1,1],[0,0,1],[0,1,0]
def majority(*models):
    return [int(sum(row)>=2) for row in zip(*models)]
assert majority(a,b,c)==[0,1,1] and majority(a,a,c)==[1,1,1]
centers,counts=env["K18"]["mini_batch"]([3,7],[1.,9.],[2,2])
assert counts==[3,3] and all(isclose(x,y) for x,y in zip(centers,[5/3,25/3]))
votes,combine=env["K19"]["votes"],env["K19"]["combine"]
assert [combine(votes(dict(urgent=u,planned_days=d))) for u,d in [(False,4),(True,1)]]==[1,None]
assert 4/16==.25 and 4+4/16==4.25
rows=env["K25"]["rows"]
assert sum(s>=.3 for _,s,_ in rows)==3 and all(s>=.3 for _,s,y in rows if y)
weights=[1-1,1];bias=1-1
assert weights==[0,1] and weights[0]*1+weights[1]*0+bias==0
assert 8/16==.5 and 16/8==2
world=env["K32"]["LineWorld"](3)
for move in [1,-1,1]:
    observation=world.step(move)
assert observation==({"position":1,"steps_left":0},0,False,True)
try:
    world.step(1)
except RuntimeError:
    pass
else:
    raise AssertionError("post-terminal step accepted")
rain_late,rain_on_time,sun_late,sun_on_time=1,3,1,5
late=rain_late+sun_late
rain=rain_late+rain_on_time
total=rain+sun_late+sun_on_time
assert (F(late,total),F(rain_late,late),F(rain_late,total),F(rain_late,rain))==(F(1,5),F(1,2),F(1,10),F(1,4))
assert sum(t<=100 for t in [50,100,101,110])/4==.5 and 2<=2 and 7<=7
assert .4<=.5 and .4>.2
model=env["K38"]["model"]
assert env["K38"]["predict"](model,3)==7
with tempfile.TemporaryDirectory() as work:
    path=Path(work)/"model.json"
    raw=json.dumps(dict(model,schema=2)).encode()
    path.write_bytes(raw)
    try:
        env["K38"]["load_model"](path,hashlib.sha256(raw).hexdigest())
    except ValueError as exc:
        assert "contract" in str(exc)
    else:
        raise AssertionError("unknown schema accepted")
assert sum(i%7 for i in range(50003))==150004
assert env["K41"]["terminology"](False,True)=="replicable"
print("PASS 19 workshop transfer solution cross-checks")
