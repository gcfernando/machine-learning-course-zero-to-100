import numpy as np
from sklearn.preprocessing import Normalizer,MaxAbsScaler
query = [6,8]
row=np.asarray([query],dtype=float)
normalized=Normalizer().transform(row)
print(np.round(normalized,3).tolist())
assert np.isclose(np.linalg.norm(normalized),1) or np.linalg.norm(row)==0
scaler=MaxAbsScaler().fit([[0,4],[-6,2]])
print(np.round(scaler.transform(row),3).tolist())
