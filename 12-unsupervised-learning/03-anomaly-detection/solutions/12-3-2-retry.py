from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.neighbors import LocalOutlierFactor
query = 22
training=[[10],[12],[14],[16],[18],[13],[15],[11]]
models=[IsolationForest(random_state=0,contamination=.1),OneClassSVM(gamma=.05,nu=.1),LocalOutlierFactor(n_neighbors=3,novelty=True,contamination=.1)]
for model in models:
    model.fit(training)
    print(type(model).__name__,int(model.predict([[query]])[0]))
