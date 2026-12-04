import numpy as np
query = 0
vectors=np.array([[1.,0.],[0.,1.],[1.,1.]])
logits=vectors@vectors[query]/np.sqrt(2)
full=np.exp(logits-logits.max());full/=full.sum()
masked=np.where(np.arange(3)<=query,logits,-np.inf)
causal=np.exp(masked-np.max(masked));causal/=causal.sum()
print(np.round(full,4).tolist())
print(np.round(causal,4).tolist())
print(np.round(causal@vectors,4).tolist())
assert np.isclose(causal.sum(),1) and np.all(causal[query+1:]==0)
