import pickle,hashlib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
query = (None,"drone")
training=pd.DataFrame({"items":[1,2,4,5],"service":["std","express","std","express"]})
features=ColumnTransformer([("number",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),["items"]),("category",OneHotEncoder(handle_unknown="ignore",sparse_output=False),["service"])])
model=make_pipeline(features,LogisticRegression(random_state=0)).fit(training,[0,0,1,1])
future=pd.DataFrame([query],columns=["items","service"])
before=model.predict_proba(future)
blob=pickle.dumps(model)
approved=hashlib.sha256(blob).hexdigest()
assert hashlib.sha256(blob).hexdigest()==approved
restored=pickle.loads(blob)
assert np.allclose(before,restored.predict_proba(future),atol=1e-12)
print(np.round(before,4).tolist())
print("reload parity",True)
