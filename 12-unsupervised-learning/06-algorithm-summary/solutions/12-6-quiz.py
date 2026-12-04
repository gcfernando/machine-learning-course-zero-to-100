from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
query = "compress"
X=[[0,0],[.1,.2],[.2,.1],[3,3],[3.1,3.2],[3.2,3.1]]
if query=="group":
    result=KMeans(2,n_init=10,random_state=0).fit_predict(X).tolist()
elif query=="compress":
    result=PCA(1).fit_transform(X).round(3).tolist()
elif query=="screen":
    result=IsolationForest(contamination=.2,random_state=0).fit_predict(X).tolist()
else:
    raise ValueError("choose group, compress or screen")
print(query)
print(result)
assert len(result)==len(X)
