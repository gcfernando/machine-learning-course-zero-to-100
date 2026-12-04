"""Sample a known posterior to inspect mixing and simulation error."""
import random
from statistics import mean

def density(p):
    # Three successes, one failure and a uniform prior yield Beta(4,2).
    return p**3*(1-p) if 0<p<1 else 0

def metropolis(start,step,seed):
    rng=random.Random(seed)
    p=start
    kept=[]
    moves=0
    for i in range(25000):
        proposal=p+rng.uniform(-step,step)
        if rng.random()<min(1,density(proposal)/density(p)):
            p=proposal
            moves+=1
        if i>=5000:
            kept.append(p)
    return mean(kept),moves/25000

for initial,seed in [(0.1,17),(0.9,27)]:
    estimate,acceptance=metropolis(initial,0.3,seed)
    assert abs(estimate-4/6)<0.025
    print("start",initial,"posterior mean",round(estimate,3),"accept fraction",round(acceptance,3))
# Tiny steps can give a high acceptance rate while exploring very little.
for initial in [0.1,0.9]:
    print("tiny steps",initial,round(metropolis(initial,0.0001,17)[0],3))
