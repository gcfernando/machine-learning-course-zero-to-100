import numpy as np
from sklearn.preprocessing import PowerTransformer
query = -1
transform=PowerTransformer(method="yeo-johnson").fit([[-2],[-1],[0],[1],[4],[10]])
encoded=transform.transform([[query]])
print(round(float(transform.lambdas_[0]),4))
print(round(float(encoded[0,0]),4))
restored=transform.inverse_transform(encoded)
assert np.allclose(restored,[[query]],atol=1e-8)
print(round(float(restored[0,0]),6))
