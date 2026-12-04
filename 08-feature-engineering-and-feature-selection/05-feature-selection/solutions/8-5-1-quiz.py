import numpy as np
from sklearn.feature_selection import chi2
query = [5,1]
training=np.array([[0,1],[1,1],[2,1],[3,1]])
labels=[0,0,1,1]
scores,_=chi2(training,labels)
selected=int(np.argmax(scores))
print(np.round(scores,4).tolist(),selected)
print(query[selected])
assert np.all(training>=0) and selected==0
