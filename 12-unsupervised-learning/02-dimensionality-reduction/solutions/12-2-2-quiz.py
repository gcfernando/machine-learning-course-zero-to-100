import numpy as np
from sklearn.manifold import TSNE
query = 6
rng=np.random.default_rng(7)
X=np.vstack([rng.normal(0,.1,(10,3)),rng.normal(2,.1,(10,3))])
model=TSNE(n_components=2,perplexity=query,random_state=0,max_iter=500,init="pca",learning_rate="auto")
embedding=model.fit_transform(X)
print(embedding.shape)
print(round(float(model.kl_divergence_),4))
print("new data transform",hasattr(model,"transform"))
assert np.isfinite(embedding).all()
