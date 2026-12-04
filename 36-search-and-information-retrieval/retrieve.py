"""Local lexical, dense and hybrid search with fixed binary relevance judgments."""
from collections import Counter, defaultdict
from math import hypot, log, log2
from statistics import mean

# Hand-assigned teaching vectors. First coordinate measures maintenance content.
docs = {"A":("clean air filter", (1,0)), "B":("replace clogged strainer", (.95,.05)),
        "C":("filter invoice by date", (.1,.9)), "D":("pay invoice online", (0,1))}
terms = {key: Counter(text.split()) for key,(text,_) in docs.items()}
postings = defaultdict(list)
for key, counts in terms.items():
    for token in counts:
        postings[token].append(key)
avg_length = mean(sum(counts.values()) for counts in terms.values())

def bm25(query, key):
    counts = terms[key]
    score = 0.0
    for term in query:
        df = len(postings[term])
        idf = log(1+(len(docs)-df+.5)/(df+.5))
        tf = counts[term]
        size = sum(counts.values())/avg_length
        score += idf*tf*2.2/(tf+1.2*(.25+.75*size))
    return score

def cosine(a,b):
    return sum(x*y for x,y in zip(a,b))/(hypot(*a)*hypot(*b))

def ranking(scores):
    return sorted(scores,key=lambda key:(-scores[key],key))

def metrics(order,relevant,k=2):
    hits = [int(key in relevant) for key in order[:k]]
    gain = sum(hit/log2(rank+1) for rank,hit in enumerate(hits,1))
    ideal = sum(1/log2(rank+1) for rank in range(1,min(k,len(relevant))+1))
    return round(sum(hits)/len(relevant),3), next((1/i for i,h in enumerate(hits,1) if h),0), round(gain/ideal,3)

print("filter postings",postings["filter"])
queries = [("filter", (1,0), {"A","B"}), ("invoice", (0,1), {"C","D"})]
for query, vector, relevant in queries:
    lexical = ranking({key:bm25(query.split(),key) for key in docs})
    dense = ranking({key:cosine(vector,coords) for key,(_,coords) in docs.items()})
    hybrid = ranking({key:1/(60+lexical.index(key)+1)+1/(60+dense.index(key)+1) for key in docs})
    # Deterministic two-stage example: the dense score reranks the top three.
    pool = hybrid[:3]
    reranked = sorted(pool,key=dense.index)
    for name, result in [("lexical",lexical),("exact dense",dense),("hybrid",hybrid),("reranked",reranked)]:
        print(query,name,result[:2],"recall, reciprocal rank, NDCG",metrics(result,relevant))
    assert metrics(dense,relevant) == (1,1,1)
