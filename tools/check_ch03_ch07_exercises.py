"""Fast independent exercise checks for 17 probability and 25 core cleaning units.

Qualitative reasoning is manually reviewed in the adjacent evidence record. Numeric
fixtures below are independently computed, never parsed from the answer keys.
"""
from contextlib import redirect_stdout
from datetime import datetime
from fractions import Fraction as F
from io import StringIO
from itertools import product
import hashlib
import json
from math import comb, isclose
from pathlib import Path
import runpy
import re
from statistics import median, multimode, pvariance

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT/"evidence/exercise-cross-review/ch03-ch07.json"


def prompt_text(path,node):
    text=(ROOT/path).read_text(encoding="utf-8-sig")
    block=text.split("<!-- node-id: "+node+";",1)[1].split("<!-- node-id:",1)[0]
    prompt=re.split(r"#{2,3} Practical quiz\s*",block,maxsplit=1)[1].split("<details",1)[0]
    prompt=re.sub(r">\s*\[!TIP\]", "",prompt)
    return " ".join(prompt.replace("> ","").split())


def arithmetic():
    out={}
    def check(node,actual,expected):
        def equal(a,b):
            if isinstance(b,(tuple,list)):
                return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
            if isinstance(a,float) or isinstance(b,float):return isclose(float(a),float(b),abs_tol=1e-12,rel_tol=1e-12)
            return a==b
        assert equal(actual,expected),(node,actual,expected)
        out[node]=actual
    tickets=["A","B","B","B","C"];retry=["blue"]+["other"]*9
    check("3.1",(F(tickets.count("B"),len(tickets)),F(retry.count("blue"),len(retry))),(F(3,5),F(1,10)))
    check("3.1.1",(F(3,3+6),4-3,F(2,2+8),3-2),(F(1,3),1,F(1,5),1))
    x=[0,1,1,2];z=[1,1,3,3]
    check("3.1.2",(sum(x)/4,x.count(1)/4,sum(v<=1 for v in x)/4,pvariance(x),sum(z)/4,pvariance(z)),(1,.5,.75,.5,2,1))
    check("3.1.3",(sum(sum(x)==2 for x in product([0,1],repeat=4))/16,sum(any(x) for x in product([0,1],repeat=2))/4),(.375,.75))
    check("3.1.4",(pvariance([sum(x)/2 for x in product([0,1],repeat=2)]),pvariance([sum(x)/8 for x in product([0,1],repeat=8)])),(.125,.03125))
    groups=[[2,4],[8,10]];centers=[sum(x)/2 for x in groups]
    check("3.1.5",(sum(centers)/2,sum(pvariance(x) for x in groups)/2,pvariance(centers),pvariance(groups[0]+groups[1]),.75*3+.25*7),(6,1,9,10,4))
    original=[2,2,3,4,19];changed=[2,2,3,4,29]
    check("3.2",(sum(changed)/5-sum(original)/5,(max(changed)-min(changed))-(max(original)-min(original)),median(changed),multimode(changed),median(abs(x-median(changed)) for x in changed),multimode([2,2,3,4,4])),(2,10,3,[2],1,[2,4]))
    check("3.3",(F(2,8),F(1,4)),(F(1,4),F(1,4)))
    check("3.3.1",(.6*.25+.4*.75,1*.25+0*.75),(.45,.25))
    check("3.3.2",(sum(comb(5,k) for k in range(4,6))/2**5,1/2**6),(.1875,.015625))
    check("3.3.3",(100*(90/200-80/200),100*(4/200-4/200),100*(10/200-4/200)),(5,0,3))
    samples=list(product([0,1],repeat=4))
    check("3.3.4",(sum(abs(sum(s)/4-.5)<=0 for s in samples),sum(abs(sum(s)/4-.5)<=.5 for s in samples)),(6,16))
    check("3.3.5",(len([50]*4),sum([50]*4)),(4,200))
    check("3.3.6",(300-285,(520-500)**2/500+(480-500)**2/500),(15,1.6))
    check("3.4",((2,2+4),2/(2+2+4),(2+2,2+4),4/(4+6)),((2,6),.25,(4,6),.4))
    check("3.5",(.75*.1+.25*.3,.75*.15+.25*.35),(.15,.20))
    groups={"day":[1]*4,"night":[0]*4+[1]}
    check("3.5.1",(len(set(groups["day"]))==2,len(set(groups["night"]))==2),(False,True))
    observed=[x for x in [None,0,0,8] if x is not None]
    check("7.1",(len(observed),sum(observed)/len(observed),sum([0,6])/2),(3,8/3,3))
    tokens=["-","0","?","8"]
    parsed=[None if x in {"-","?",""} else int(x) for x in tokens]
    check("7.1.1",(parsed,parsed.count(None)),([None,0,None,8],2))
    check("7.1.2",((5+3*1)/4,(5+3*9)/4,(8+0)/2,(8+10)/2),(2,8,4,9))
    replacement=median([1,5,7]);check("7.1.3",([replacement if x is None else x for x in [90,None]],median([2,6])),([90,5],4))
    rows=[(2,1),(2,None),(3,1),(None,None)]
    check("7.1.3.1",(sum(None not in x for x in rows),sum(x[0] is not None for x in rows)),(2,3))
    check("7.1.3.2",(8,(8+20)/2),(8,14))
    training=[(1,3),(4,9)];query=1.8
    nearest=min(training,key=lambda x:abs(x[0]-query))
    tied=[x[1] for x in training if abs(x[0]-2.5)==1.5]
    check("7.1.3.3",(nearest[1],sum(tied)/len(tied)),(3,6))
    check("7.1.3.4",[(7 if x is None else x,int(x is None)) for x in [7,None,2]],[(7,0),(7,1),(2,0)])
    rows=[("X",2),("Y",2),("X",2)]
    check("7.2",list(dict.fromkeys(rows)),[("X",2),("Y",2)])
    seen=set();replays=0
    for identity in ["P3","P3","P4"]:
        if identity in seen:replays+=1
        else:seen.add(identity)
    check("7.2.1",(len(seen),replays),(2,1))
    check("7.3",((500*.001,3),(500*.001+3)/2),((.5,3),1.75))
    check("7.3.1",datetime.strptime("05/06/2025","%d/%m/%Y").date().isoformat(),"2025-06-05")
    for fmt in ["%d/%m/%Y","%m/%d/%Y"]:
        try:datetime.strptime("31/02/2025",fmt)
        except ValueError:pass
        else:raise AssertionError("Invalid date accepted")
    raw={"id":"00007","region":"NA","amount":""}
    parsed=(raw["id"],raw["region"],None if raw["amount"]=="" else float(raw["amount"].replace(",",".")))
    check("7.3.1.1",parsed,("00007","NA",None))
    aliases={"std":"standard","standard":"standard","st":"standard"}
    check("7.3.2",[aliases.get(x.casefold(),"review") for x in ["ST","STA"]],["standard","review"])
    check("7.3.3",[b>=a for a,b in [(5,5),(7,4)]],[True,False])
    check("7.5",("000",int("2"),{"0":False,"1":True}["0"]),("000",2,False))
    check("7.5.1",([x for x in "not damaged".split() if x!="not"],"damaged".split()),(["damaged"],["damaged"]))
    mapping={"yes":True,"no":False};check("7.5.2",[mapping.get(x) for x in ["yes","no",""]],[True,False,None])
    start=datetime.fromisoformat("2025-06-02T14:00:00+01:00");end=datetime.fromisoformat("2025-06-02T14:45:00+00:00")
    check("7.5.3",(end-start).total_seconds()/60,105)
    check("7.5.4",(float("9007199254740992")==float("9007199254740993"),float("1e4")==10000),(True,True))
    check("7.5.5",all(0<=v<=255 for row in [[10,20,30],[0,300,90]] for v in row),False)
    lat,lon=12,95;check("7.5.6",(-90<=lat<=90 and -180<=lon<=180),True)
    check("7.6",(9-1,0/1),(8,0))
    positives=10;alerts=100
    check("7.6.1",(positives/alerts,positives/positives,0/positives),(.1,1,0))
    return out


def main():
    review=json.loads(EVIDENCE.read_text(encoding="utf-8"))
    assert len(review["units"])==42
    assert sum(r["id"].startswith("3.") for r in review["units"])==17
    assert sum(r["id"].startswith("7.") for r in review["units"])==25
    manifest=json.loads((ROOT/"course-manifest.json").read_text())
    expected={n["id"] for n in manifest["nodes"] if "quiz" in n and (n["id"].startswith("3.") or (n["id"].startswith("7.") and not n["id"].startswith("7.4")))}
    assert {r["id"] for r in review["units"]}==expected,"Review must cover the exact 42 core units"
    numeric=arithmetic();results=[]
    for row in review["units"]:
        assert prompt_text(row["lesson"],row["id"])==row["reviewed_main_prompt"],(row["id"],"main exercise changed")
        for path,digest in row["reviewed_files"].items():
            assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,(row["id"],"reviewed text changed",path)
        output=StringIO()
        with redirect_stdout(output):runpy.run_path(str(ROOT/row["script"]),run_name="__main__")
        results.append({"id":row["id"],"arithmetic_or_contract_fixture":row["id"] in numeric,"worked_script_output":output.getvalue().strip(),"manual_answer_review":"main and fresh retry reviewed; see rubric"})
    assert set(numeric)<=set(r["id"] for r in review["units"])
    result={"units":42,"chapters":{"03":17,"07_core":25},"arithmetic_or_contract_fixture_units":len(numeric),"qualitative_only_units":42-len(numeric),"results":results}
    (EVIDENCE.parent/"ch03-ch07-runs.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="results"},indent=2))

if __name__=="__main__":main()
