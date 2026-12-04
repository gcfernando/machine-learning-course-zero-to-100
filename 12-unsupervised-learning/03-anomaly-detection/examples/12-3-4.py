import numpy as np
from sklearn.covariance import EllipticEnvelope
from sklearn.ensemble import IsolationForest
query = 2
rng=np.random.default_rng(7)
training=rng.normal(size=(50,2))
later=np.array([[0,0],[6,6],[1,1],[-.2,.3],[-7,5]])
labels=[0,1,None,0,1]
models=[EllipticEnvelope(contamination=.1,random_state=0),IsolationForest(contamination=.1,random_state=0)]
for model in models:
    model.fit(training)
    scores=-model.score_samples(later)
    ordered=sorted(range(len(later)),key=lambda i:(-scores[i],i))[:query]
    known=[labels[i] for i in ordered if labels[i] is not None]
    print(type(model).__name__,ordered,len(known),sum(known),len(ordered)-len(known))
    assert len(ordered)<=query
