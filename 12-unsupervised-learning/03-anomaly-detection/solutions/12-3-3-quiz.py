import numpy as np
from sklearn.metrics import average_precision_score,precision_recall_curve,auc
query = 3
scores=np.array([.9,.8,.6,.1]);labels=np.array([0,1,1,0])
ordered=np.argsort(-scores,kind="stable")[:query]
print(int(labels[ordered].sum()),len(ordered),round(float(labels[ordered].mean()),4))
precision,recall,_=precision_recall_curve(labels,scores)
print(round(average_precision_score(labels,scores),4))
print(round(auc(recall,precision),4))
