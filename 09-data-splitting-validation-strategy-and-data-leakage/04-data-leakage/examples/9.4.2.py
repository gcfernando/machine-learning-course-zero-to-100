import numpy as np
from sklearn.impute import SimpleImputer
train = np.array([[2.],[4.],[np.nan]])
evaluation = np.array([[100.],[np.nan]])
imputer = SimpleImputer(strategy="median").fit(train)
print("training median", imputer.statistics_.tolist())
print(imputer.transform(evaluation).ravel().tolist())
contaminated = SimpleImputer(strategy="median").fit(np.vstack([train,evaluation]))
print("INVALID all-data median", contaminated.statistics_.tolist())
assert imputer.statistics_[0] == 3
