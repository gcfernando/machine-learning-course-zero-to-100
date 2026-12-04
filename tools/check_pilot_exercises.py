"""Independent bounded checks for 36 unchanged pilot exercise/retry prompts."""
from contextlib import redirect_stdout
from datetime import datetime
from io import StringIO
from pathlib import Path
from statistics import mean, median, pstdev, quantiles
import copy,csv,hashlib,json,os,re,runpy,subprocess,sys,tempfile,venv
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LinearRegression
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import cleaning
import stock
REVIEW=ROOT/"evidence/exercise-cross-review/pilot-reviewed.json"


def block(path,node):
    text=(ROOT/path).read_text(encoding="utf-8-sig")
    marker="<!-- node-id: "+node+";"
    if marker in text:text=text.split(marker,1)[1].split("<!-- node-id:",1)[0]
    return text


def normalized(text):
    text=re.sub(r"</?(?:strong|summary|details|a)\b[^>]*>","",text)
    text=re.sub(r"(?m)^> ?", "",text)
    text=re.sub(r"\[!(?:TIP|NOTE|WARNING|IMPORTANT)\]", "",text)
    return " ".join(text.split())


def call(args,cwd,code=0):
    p=subprocess.run([sys.executable,*map(str,args)],cwd=cwd,capture_output=True,text=True)
    assert p.returncode==code,(args,p.returncode,p.stdout,p.stderr)
    return p.stdout.strip(),p.stderr.strip()


def fixtures():
    out={}
    def save(node,value):out[node]=value
    def row(identity,count,service="standard"):return dict(order_id=identity,service=service,items=str(count))
    for counts in [[2,4,6],[3,5]]:
        a=np.array(counts,dtype=np.float32)
        assert int((a*2).sum())==2*sum(counts) and a.nbytes==4*len(counts)
    save("1.1.2",dict(main_sum=24,main_float32_bytes=12,main_float64_bytes=24,retry_sum=16,retry_float32_bytes=8))
    model=LinearRegression().fit([[1],[2],[3]],[4,7,10]);assert np.isclose(model.predict([[4]])[0],13)
    model2=LinearRegression().fit([[1],[2],[3]],[6,10,14]);assert np.isclose(model2.predict([[5]])[0],22)
    save("1.2.4",dict(main_prediction=13,main_baseline=mean([4,7,10]),retry_prediction=22,retry_baseline=mean([6,10,14])))
    a=np.arange(8,dtype=np.int64).reshape(2,4);view=a[0,:];copied=view.copy();view[0]=9
    assert a.nbytes==64 and a[0,0]==9 and copied[0]==0
    assert (a+[10,20,30,40]).tolist()==[[19,21,32,43],[14,25,36,47]]
    b=np.arange(6,dtype=np.int64).reshape(3,2);assert b.nbytes==48 and (b+[10,20]).shape==(3,2)
    save("1.2.5",dict(main_bytes=a.nbytes,retry_bytes=b.nbytes,view_changes_original=True,copy_independent=True))
    assert json.loads(json.dumps({"input":[1,3,8],"total":sum([1,3,8])}))["total"]==12
    save("1.3.1",dict(main_total=12,retry_total=sum([0,5]),actual_interpreter=sys.executable))
    a=np.array([[1,2],[3,4]],dtype=np.float32);b=np.ones((2,1),dtype=np.float32);c=a@b
    retry=np.array([[2,5,1]],dtype=np.float32)@np.ones((3,1),dtype=np.float32)
    assert c.tolist()==[[3],[7]] and c.nbytes==8 and retry.tolist()==[[8]] and retry.nbytes==4
    save("1.3.4",dict(main=c.tolist(),main_multiplications=4,main_bytes=8,retry=retry.tolist(),retry_multiplications=3,retry_bytes=4))
    assert [x>30 for x in [14,42]]==[False,True]
    save("7.4",dict(main_flags=[False,True],retry_raw=44,retry_approved_correction=4.4,source_judgment="manual review"))
    assert [x>30 for x in [29,30,31]]==[False,False,True] and [x>35 for x in [34,35,36]]==[False,False,True]
    save("7.4.1",dict(main_flags=[False,False,True],retry_flags=[False,False,True]))
    gaps=lambda x:[b-a for a,b in zip(x,x[1:])]
    assert max(gaps([11,13,15,17,39]))==22 and max(gaps([8,10,12,38]))==26
    save("7.4.1.1",dict(main_largest_gap=22,retry_largest_gap=26,unit="reading units"))
    scores=[]
    for x in [[2,4,6,40],[3,5,7,41]]:
        center=mean(x);z=(x[-1]-center)/pstdev(x);m=median(x);mad=median(abs(v-m) for v in x);modified=.6745*(x[-1]-m)/mad
        q1,_,q3=quantiles(x,method="inclusive");lo=q1-1.5*(q3-q1);hi=q3+1.5*(q3-q1)
        assert [abs(z)>3,abs(modified)>3.5,x[-1]<lo or x[-1]>hi]==[False,True,True]
        scores.append(dict(z=z,modified_z=modified,q1=q1,q3=q3,lower=lo,upper=hi,flags=[False,True,True]))
    assert scores[0]["lower"]==-13 and scores[0]["upper"]==31 and scores[1]["lower"]==-12 and scores[1]["upper"]==32
    save("7.4.1.2",dict(main=scores[0],retry=scores[1]))
    detector=IsolationForest(random_state=7,n_estimators=100,contamination=.1).fit([[10],[12],[14],[16],[18]])
    assert detector.predict([[12],[50]]).tolist()==[1,-1] and detector.predict([[16],[60]]).tolist()==[1,-1]
    save("7.4.1.3",dict(main_codes=[1,-1],retry_codes=[1,-1],fitting_values=[10,12,14,16,18]))
    contract=cleaning.fit([row("seed",4)])
    clean,audit=cleaning.apply([row("A",45),row("B","many"),row("C",80),row("D",-2)],contract)
    assert [x["items"] for x in clean]==[45,80] and all(x["high"] for x in clean)
    assert [x["reason"] for x in audit]==["invalid_count","negative_count"]
    save("7.4.2",dict(retained=[45,80],quarantined=["many","-2"],reasons=[x["reason"] for x in audit]))
    dev=[4,6,40];task=[2,4,6,8,40];retry=[3,5,7,9,41]
    predictions=lambda x:[mean(x),mean(min(v,20) for v in x),median(x)]
    mae=lambda ps:[mean(abs(v-p) for v in dev) for p in ps]
    assert predictions(task)==[12,8,6] and np.allclose(mae(predictions(task)),[14,38/3,12])
    assert mean(task[:-1]+[400])==84 and median(task[:-1]+[400])==6
    assert predictions(retry)==[13,8.8,7] and np.allclose(mae(predictions(retry)),[43/3,38.8/3,37/3])
    changed=retry[:-1]+[401];assert predictions(changed)==[85,8.8,7] and np.allclose(mae(predictions(changed)),[205/3,38.8/3,37/3])
    same=[7]*4;assert median(abs(x-median(same)) for x in same)==0 and quantiles(same,method="inclusive")[2]-quantiles(same,method="inclusive")[0]==0
    save("7.4.3",dict(main_constants=predictions(task),main_mae=mae(predictions(task)),retry_constants=predictions(retry),retry_mae=mae(predictions(retry)),refitted_changed_constants=predictions(changed),refitted_changed_mae=mae(predictions(changed)),zero_spread_no_division=True))
    with tempfile.TemporaryDirectory(prefix="pilot-exercises-") as temporary:
        work=Path(temporary);(work/"examples").mkdir();(work/"practice").mkdir()
        for path,message in [("practice/greeting.py","practice/greeting.py"),("work-count.py","work/count.py"),("examples/welcome.py","Welcome to my course"),("examples/retry.py","Ready"),("examples/topic-32.2.py","I opened my course")]:
            (work/path).write_text("print("+repr(message)+")",encoding="utf-8");actual,_=call([path],work);assert actual==message
        save("32.1",dict(main_output="practice/greeting.py",retry_output="work/count.py",path_parts_checked=Path("work/count.py").parts==("work","count.py")))
        save("32.1.1",dict(main_output="Welcome to my course",retry_output="Ready",extension=Path("examples/welcome.py").suffix))
        (work/"examples/topic-32.2.py").write_text('print("My next attempt")',encoding="utf-8");assert call(["examples/topic-32.2.py"],work)[0]=="My next attempt"
        save("32.2",dict(main_output="I opened my course",retry_output="My next attempt"))
        environment=work/"environment";venv.EnvBuilder(with_pip=False).create(environment)
        interpreter=environment/("Scripts/python.exe" if os.name=="nt" else "bin/python")
        greeting=work/"examples/hello.py";greeting.write_text('print("My first run")',encoding="utf-8")
        def envrun(path):return subprocess.run([str(interpreter),str(path)],cwd=work,capture_output=True,text=True)
        wrong=envrun("examples/helloo.py");assert wrong.returncode==2
        right=envrun("examples/hello.py");assert right.returncode==0 and right.stdout.strip()=="My first run"
        greeting.write_text('print("Again")',encoding="utf-8");assert envrun("examples/hello.py").stdout.strip()=="Again"
        version=subprocess.run([str(interpreter),"--version"],capture_output=True,text=True,check=True).stdout.strip()
        save("32.2.1",dict(venv_interpreter=str(interpreter),version=version,missing_path_status=2,recovered_output="My first run",retry_output="Again"))
        saved=work/"contract.json";target=work/"result"
        command=[str(ROOT/"cleaning.py"),"fit",str(ROOT/"data/cleaning/train-orders.csv"),"--contract",str(saved),"--output",str(target)]
        trained,_=call(command,work);assert "raw=7 clean=5 duplicate=1 quarantined=1 replacement=4" in trained
        command[1]="apply";command[2]=str(work/"absent.csv");_,error=call(command,work,2);assert "Cleaning stopped" in error
        command[2]=str(ROOT/"data/cleaning/evaluation-orders.csv");recovered,_=call(command,work);assert recovered=="raw=3 clean=2 duplicate=0 quarantined=1 replacement=4"
        bad=work/"bad.csv";bad.write_text("order_id,service,quantity\nX,standard,1\n",encoding="utf-8");command[2]=str(bad)
        _,error=call(command,work,2);assert "Required header is order_id,service,items" in error
        bad.write_text("order_id,service,items\nX,standard,1\n",encoding="utf-8");assert "clean=1" in call(command,work)[0]
        save("40.3.2",dict(later_summary=recovered,missing_file_status=2,wrong_header_status=2,path_and_header_recovery=True))
    prediction=lambda items:items>=3
    assert [prediction(v) for v in [2,5,3]]==[False,True,True]
    save("32.3",dict(main=False,retry=[True,True]))
    predicted=[prediction(v) for v in [2,3,6]];assert predicted==[False,True,True] and sum(a==b for a,b in zip(predicted,[False,False,True]))==2
    assert [prediction(v) for v in [1,4]]==[False,True]
    save("32.3.1",dict(main_predictions=["No","Yes","Yes"],main_agreements=2,retry_predictions=["No","Yes"],retry_agreements=1))
    def choose(rows,candidates):
        scores=[sum((x>=t)==y for x,y in rows) for t in candidates]
        return candidates[scores.index(max(scores))],scores
    best,scores=choose([(1,False),(2,False),(3,True),(4,True)],[2,3,4]);assert (best,scores)==(3,[3,4,3])
    retry_best,retry_scores=choose([(1,False),(2,True),(3,True)],[2,3]);assert (retry_best,retry_scores)==(2,[3,2])
    save("32.3.2",dict(main_scores=scores,main_threshold=best,main_final_prediction=5>=best,retry_scores=retry_scores,retry_threshold=retry_best,retry_prediction=4>=retry_best))
    assert 4-3==1 and 5-2==3;save("32.4",dict(main_remaining=1,retry_remaining=3,practice_plan="manually reviewed; no learner-performance claim"))
    assert sum([2,6])==8 and mean([2,6])==4 and mean([1,7])==4
    save("32.4.1",dict(main_total_minutes=8,main_mean_minutes=4,retry_total_minutes=8,retry_mean_minutes=4,actual_learner_score=None))
    save("33.1",dict(main_first_count=4,main_total=4+2,retry_first_count=0,retry_total=0+5));assert 4+2==6 and 0+5==5
    assert 180/60==3 and mean([180/60,5])==4 and mean([60/60,3])==2
    save("33.1.1",dict(main_minutes=3,main_mean=4,retry_minutes=1,retry_mean=2))
    assert 100*3/6==50 and 6/3==2 and 100*2/8==25 and 8/2==4
    save("33.1.1.1",dict(main_percentage=50,main_orders_per_hour=2,retry_percentage=25,retry_orders_per_hour=4))
    assert 7-2==5 and 4-6==-2;save("33.1.st01",dict(main_new_count=7,main_change=5,retry_new_count=4,retry_change=-2))
    assert len(list(csv.DictReader(StringIO("id,count\n"+"X,1\n"*6))))==6
    save("40.1",dict(main_records=6,retry_records=4,header_not_a_record=True))
    clean,_=cleaning.apply([row("X1",""),row("X2",0)],contract);assert clean[0]["filled"] and not clean[1]["filled"]
    save("40.1.1",dict(blank_is_missing=True,zero_is_recorded=True))
    assert 8-1-2==5 and 9-2-1==6;save("40.2",dict(main_accepted=5,retry_accepted=6))
    clean,audit=cleaning.apply([row("Q1",3),row("Q1",8)],contract);assert clean==[] and [x["reason"] for x in audit]==["conflicting_id"]*2
    clean,_=cleaning.apply([row("Q2",8),row("Q3",8)],contract);assert len(clean)==2
    save("40.2.1",dict(conflicting_Q1_both_quarantined=True,equal_quantity_separate_ids_preserved=True))
    for values,later,expected in [([2,6,8],100,6),([3,7,9],200,7)]:
        fitted=cleaning.fit([row(str(i),v) for i,v in enumerate(values)]);frozen=copy.deepcopy(fitted)
        clean,_=cleaning.apply([row("A",later),row("B","")],fitted)
        assert [x["items"] for x in clean]==[later,expected] and fitted==frozen
    save("40.2.2",dict(main_replacement=6,retry_replacement=7,training_only=True))
    for replacement,later in [(6,80),(7,90)]:
        c=dict(contract,replacement=replacement);clean,_=cleaning.apply([row("A",later),row("B","")],c)
        assert [x["items"] for x in clean]==[later,replacement] and [x["high"] for x in clean]==[True,False]
    save("40.3",dict(main_counts=[80,6],retry_counts=[90,7],flags=[True,False]))
    clean,audit=cleaning.apply([row("M","","Moon")],dict(contract,replacement=5));assert clean[0]["items"]==5 and clean[0]["service"]=="unknown" and audit[0]["service"]=="Moon"
    clean,audit=cleaning.apply([row("B","","")],dict(contract,replacement=6));assert clean[0]["service"]=="missing" and clean[0]["items"]==6 and audit[0]["service"]==""
    save("40.3.1",dict(main_count=5,main_category="unknown",raw_Moon_preserved=True,retry_count=6,retry_category="missing",raw_blank_preserved=True))
    assert datetime.strptime("03/04/2026","%m/%d/%Y").date().isoformat()=="2026-03-04" and datetime.strptime("12/31/2026","%m/%d/%Y").date().isoformat()=="2026-12-31"
    save("40.3.3",dict(main_id="0007",main_date="2026-03-04",main_amount="2.50",region="NA",retry_id="0008",retry_date="2026-12-31",retry_amount=None))
    stock_train=stock.read_stock(ROOT/"data/cleaning/stock-train.csv");c=cleaning.fit(stock_train);c.update(known_services=["north","south"],aliases={});frozen=copy.deepcopy(c)
    main_clean,main_audit=cleaning.apply(stock_train,c);later,later_audit=cleaning.apply(stock.read_stock(ROOT/"data/cleaning/stock-later.csv"),c)
    assert c["replacement"]==5 and [(x["order_id"],x["items"]) for x in main_clean]==[("S1",3),("S2",5),("S3",9),("S4",5)]
    assert [x["reason"] for x in main_audit]==["duplicate","invalid_count"] and [x["items"] for x in later]==[99,5] and c==frozen and later[0]["high"] and later_audit[0]["service"]=="west"
    retry=[row(k,v,"north") for k,v in [("R1",2),("R2",7),("R3",11),("R4",""),("R2",7),("R5","bad")]]
    rc=cleaning.fit(retry);rc.update(known_services=["north","south"],aliases={});retry_clean,retry_audit=cleaning.apply(retry,rc);retry_later,ra=cleaning.apply([row("U1",88,"west"),row("U2","","north")],rc)
    assert rc["replacement"]==7 and [x["items"] for x in retry_clean]==[2,7,11,7] and [x["reason"] for x in retry_audit]==["duplicate","invalid_count"] and [x["items"] for x in retry_later]==[88,7] and retry_later[0]["high"] and ra[0]["service"]=="west"
    for node in ["40.4","40.4.1"]:save(node,dict(main_clean=main_clean,main_audit=main_audit,later_clean=later,later_audit=later_audit,replacement=5,retry_clean=retry_clean,retry_audit=retry_audit,retry_later=retry_later,retry_replacement=7))
    return out


def main():
    reviewed=json.loads(REVIEW.read_text(encoding="utf-8"));checks=fixtures();assert len(checks)==36
    reports=[];before=Path.cwd()
    try:
        os.chdir(ROOT)
        for row in reviewed["units"]:
            for path,text in row["reviewed_text"].items():
                current=block(path,row["id"]) if path==row["lesson"] else (ROOT/path).read_text(encoding="utf-8-sig")
                assert normalized(current)==text,(row["id"],"reviewed exercise text changed",path)
            output=StringIO()
            with redirect_stdout(output):
                if row.get("script"):
                    script=ROOT/row["script"];assert hashlib.sha256(script.read_bytes()).hexdigest()==row["script_sha256"]
                    runpy.run_path(str(script),run_name="__main__")
                else:
                    code=re.search(r"```python\s*\n(.*?)```",block(row["lesson"],row["id"]),re.S).group(1)
                    exec(compile(code,row["lesson"],"exec"),{"__name__":"__main__"})
            reports.append(dict(id=row["id"],status="passed",main_review="passed",retry_review="passed",independent_solutions=row["independent_solutions"],fresh_fixtures=checks[row["id"]],worked_source=row.get("script") or row["lesson"]+" first unchanged Python block",worked_stdout=output.getvalue().strip(),review_type="expert solution review plus executable fixtures; learner transfer not observed"))
    finally:os.chdir(before)
    assert {r["id"] for r in reports}==set(checks)
    result=dict(status="passed",units=reports,unit_count=len(reports),python=sys.version,limitations="Qualitative answers manually reviewed; file/CLI fixtures do not establish GUI/editor usability, learning outcomes or cross-platform execution.")
    target=ROOT/"evidence/exercise-cross-review/pilot-units.json";target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("PASS 36 pilot units: unchanged main/retry review, original examples, arithmetic, venv CLI and cleaning recovery fixtures")

if __name__=="__main__":main()
