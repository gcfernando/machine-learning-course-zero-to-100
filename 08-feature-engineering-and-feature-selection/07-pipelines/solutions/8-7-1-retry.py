import pickle
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
query = (None,"express")
training=pd.DataFrame({"items":[1,2,4,5],"service":["std","express","std","express"]})
transform=ColumnTransformer([("number",SimpleImputer(strategy="median"),["items"]),("category",OneHotEncoder(handle_unknown="ignore",sparse_output=False),["service"])])
transform.fit(training)
request=dict(zip(["items","service"],query))
def validate_schema(raw):
    if set(raw)!={"items","service"}:
        raise ValueError("request needs items and service only")
validate_schema(request)
future=pd.DataFrame([request])
encoded=transform.transform(future)
restored=pickle.loads(pickle.dumps(transform))
assert np.allclose(encoded,restored.transform(future),atol=1e-12)
bad=dict(request,post_call_duration=99)
try:
    validate_schema(bad)
except ValueError:
    rejected=True
else:
    raise AssertionError("extra raw field accepted")
print(transform.get_feature_names_out().tolist())
print(encoded.tolist())
print("extra field rejected",rejected)
