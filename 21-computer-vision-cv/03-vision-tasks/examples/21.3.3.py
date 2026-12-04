import numpy as np
truth = np.array([[1,1],[1,0]],dtype=bool)
pred = np.array([[1,0],[1,0]],dtype=bool)
intersection = np.logical_and(truth,pred).sum()
union = np.logical_or(truth,pred).sum()
print(round(float(intersection/union),6))
print(round(float(2*intersection/(truth.sum()+pred.sum())),6))
