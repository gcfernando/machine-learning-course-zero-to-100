import numpy as np
query = [3,2]
x=np.asarray(query,dtype=float)
alphas=(np.arange(100)+.5)/100
path=alphas[:,None]*x
average_gradient=np.column_stack([path[:,1]+1,path[:,0]]).mean(axis=0)
attribution=x*average_gradient
output=x[0]*x[1]+x[0]
print(np.round(attribution,4).tolist())
print(round(float(attribution.sum()),4),float(output))
assert np.isclose(attribution.sum(),output,atol=1e-12)
