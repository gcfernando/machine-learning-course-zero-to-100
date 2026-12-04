"""Four CPU reference experiments for the specialization checks in G.1."""
from collections import Counter
import json
from math import ceil, inf
from statistics import mean
from scipy.stats import beta

def partial_pool():
    # Fix prior strength at four pseudo-observations before fitting.
    # Empirical Bayes estimates the common prior mean from training alone.
    training={"small":[1,1],"large":[1]*6+[0]*14}
    pooled=mean(training["small"]+training["large"])
    models={}
    estimates={}
    for name in ["small","large","new"]:
        observations=training.get(name,[])
        n=len(observations)
        successes=sum(observations)
        a,b=4*pooled+successes,4*(1-pooled)+n-successes
        models[name]=dict(pooled=pooled,separate=mean(observations) if n else None,hierarchical=a/(a+b))
        estimates[name]=dict(count=n,estimates=models[name],interval90=beta.ppf([.05,.95],a,b).tolist())
    held_out={"small":[1,0,1,0],"large":[0,0,1,0],"new":[1,0,1,0]}
    for name,answers in held_out.items():
        estimates[name]["heldout_brier"]={key:(mean((p-y)**2 for y in answers) if p is not None else None) for key,p in models[name].items()}
    assert pooled<models["small"]["hierarchical"]<1 and models["new"]["separate"] is None
    return estimates

def hurdle():
    training={"quiet":[0,0,0,8],"busy":[0,4,6,8]}
    model={}
    for name,counts in training.items():
        positives=[x for x in counts if x>0]
        model[name]=(len(positives)/len(counts),mean(positives))
    assert model["quiet"][0]*model["quiet"][1]==2
    train_all=training["quiet"]+training["busy"]
    # Fixed baseline uses the empirical distribution across all training rows.
    base=(sum(x>0 for x in train_all)/len(train_all),mean(x for x in train_all if x>0))
    later=[("quiet",0),("quiet",0),("quiet",8),("busy",4),("busy",0),("busy",8)]
    def score(predict):
        errors=[];positive_errors=[];zero_prob=[]
        for name,y in later:
            p,size=predict(name)
            errors.append(abs(y-p*size))
            if y: positive_errors.append(abs(y-size))
            zero_prob.append(1-p)
        return dict(n=len(later),observed_zero_share=.5,predicted_zero_share=mean(zero_prob),positive_n=len(positive_errors),positive_size_mae=mean(positive_errors),all_count_mae=mean(errors))
    return dict(training=model,baseline=score(lambda name:base),hurdle=score(model.__getitem__))

def conformal():
    # Integer hundredths avoid floating-point tie surprises.
    observed_class_prob=[90,70,50,40]
    scores=sorted(100-p for p in observed_class_prob)
    def cutoff(alpha):
        rank=ceil((len(scores)+1)*(1-alpha))
        return scores[rank-1] if rank<=len(scores) else inf
    q=cutoff(.2)
    assert q==60 and cutoff(.1)==inf
    frozen=[([70,20,10],0),([50,40,10],1),([34,33,33],2),([10,45,45],0)]
    sets=[[i for i,p in enumerate(ps) if 100-p<=q] for ps,_ in frozen]
    assert sets==[[0],[0,1],[],[1,2]]
    return dict(cutoff=q/100,edge_case="unbounded",sets=sets,covered=sum(y in s for s,(_,y) in zip(sets,frozen)),total=len(frozen),sizes=[len(s) for s in sets])

def ratings():
    truth=[5,5];pred=[4,1]
    distances=[abs(y-p) for y,p in zip(truth,pred)]
    assert distances==[1,4]
    # Explicit project costs for missing a rating of 5 at each predicted class.
    costs={1:20,2:15,3:8,4:2,5:0}
    return dict(exact_accuracy=mean(y==p for y,p in zip(truth,pred)),distance_counts=Counter(distances),mae_steps=mean(distances),mean_cost_points=mean(costs[p] for p in pred))
if __name__=="__main__":
    print(json.dumps(dict(partial_pooling=partial_pool(),counts=hurdle(),prediction_sets=conformal(),ordered_ratings=ratings()),indent=2))
