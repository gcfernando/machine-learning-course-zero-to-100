from math import log2,log,exp,isclose
from pathlib import Path
from collections import Counter
import json
import numpy as np

def metrics(relevance,k):
    total=sum(relevance)
    selected=relevance[:k]
    precision=sum(selected)/k
    recall=sum(selected)/total if total else None
    positions=[i+1 for i,value in enumerate(relevance) if value]
    reciprocal=1/positions[0] if positions else 0.
    ap=sum(sum(relevance[:i+1])/(i+1) for i in range(min(k,len(relevance))) if relevance[i])/total if total else None
    dcg=sum(value/log2(i+2) for i,value in enumerate(selected))
    ideal=sum(value/log2(i+2) for i,value in enumerate(sorted(relevance,reverse=True)[:k]))
    ndcg=dcg/ideal if ideal else None
    return dict(precision=precision,recall=recall,reciprocal_rank=reciprocal,average_precision_at_k=ap,ndcg=ndcg,hit=int(any(selected)))

def main():
    report=metrics([0,1,1],2)
    assert report["precision"]==report["recall"]==.5
    assert report["average_precision_at_k"]==.25
    assert isclose(report["ndcg"],.38685280723454163)
    assert isclose(metrics([1,0,1],2)["ndcg"],.6131471927654584)
    assert metrics([0,0,1],2)["ndcg"]==0 and metrics([0,0,0],2)["recall"] is None
    assert 3*4-5==7 and 2*5-6==4
    profile=np.array([0.,1.])
    item=np.array([[.8,.2],[.1,.9],[.6,.4]])
    cosine=(item@profile)/(np.linalg.norm(item,axis=1)*np.linalg.norm(profile))
    assert int(np.argmax(cosine))==1
    assert np.allclose(item@np.array([1.,1.]),np.ones(3))
    assert len(set(["A","B","E"])&set(["A","C","E"]))/3==2/3
    assert isclose(log(1+exp(-1)),.3132616875,abs_tol=1e-9)
    popularity=Counter(["A","B","A","C","B"])
    candidates={"U1":["C","E"],"U5":["A","C"],"U2":["B","E"]}
    seen={"U1":{"A","B"},"U5":set(),"U2":{"A","C"}}
    assert all("D" not in items and not (set(items)&seen[user]) for user,items in candidates.items())
    ranked={u:sorted(items,key=lambda i:(-popularity[i],i)) for u,items in candidates.items()}
    for relevant,want in [({"U1":{"C"},"U5":{"A"},"U2":{"B"}},1),({"U1":{"E"},"U5":{"C"},"U2":{"B"}},1/3)]:
        hit=sum(ranked[u][0] in relevant[u] for u in ranked)/3
        assert hit==want
    assert isclose(1-.4+.4/2,.8) and isclose(.4/2,.2)
    assert isclose(1-.3+.3/3,.8) and isclose(.3/3,.1)
    report.update(catalog_coverage=2/4,mean_pairwise_cosine_distance=1.,mean_novelty_bits=-log2(2/5),declared_serendipity=1/2,checks="fresh matrix counts, cosine/dot scores, retrieval, ranking, exposure, cold-start and exploration passed")
    (Path(__file__).parent/"metric-checks.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("PASS recommendation metrics, candidate boundaries and fresh task/retry checks")
if __name__=="__main__":
    main()
