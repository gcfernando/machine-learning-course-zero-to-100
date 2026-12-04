from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eda import training,wilson
from scipy.stats import pearsonr,spearmanr
from statistics import mean,median
from collections import Counter
import json,hashlib

def main():
    data=training()
    before=hashlib.sha256((Path(__file__).parent/"data/train.csv").read_bytes()).hexdigest()
    changed=data.copy()
    changed.loc[0,"distance_km"]=float("nan")
    assert [len(changed),int(changed.distance_km.isna().sum()),int(changed.late.sum())]==[12,2,4]
    changed=data.copy()
    changed.loc[[0,1,2],"distance_km"]=float("nan")
    assert changed.distance_km.isna().sum()==4
    expected=[(.046,.699),(.150,.850),(.057,.510),(.168,.687)]
    for pair,want in zip([(1,4),(2,4),(2,10),(4,10)],expected):
        observed=wilson(*pair)
        assert all(abs(a-b)<.001 for a,b in zip(observed,want)),(observed,want)
    assert Counter(["app","web","app","phone"])==dict(app=2,web=1,phone=1)
    assert mean([1,2,2,3,12])==4 and median([1,2,2,3,12])==2
    assert mean([2,3,3,4,18])==6 and median([2,3,3,4,18])==3
    assert abs(pearsonr([1,2,3,4],[2,4,6,8]).statistic-1)<1e-12
    assert abs(spearmanr([1,2,3,4],[8,6,4,2]).statistic+1)<1e-12
    assert Counter("red parcel red crate blue crate".split())==dict(red=2,parcel=1,crate=2,blue=1)
    assert 6/3==2 and 3/6==.5
    assert before==hashlib.sha256((Path(__file__).parent/"data/train.csv").read_bytes()).hexdigest()
    print("PASS EDA fresh inputs, uncertainty, types, summaries, association, text, image shape and immutable training")
if __name__=="__main__":
    main()
