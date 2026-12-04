import math
p = [.5, .5]
q = [.75, .25]
entropy = -sum(v*math.log2(v) for v in p if v)
cross = -sum(a*math.log2(b) for a,b in zip(p,q) if a)
print(round(entropy, 6), round(cross, 6), round(cross-entropy, 6))
