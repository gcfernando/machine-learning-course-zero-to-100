import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.feature_extraction.text import CountVectorizer
import statsmodels.api as sm

x = np.arange(1, 5, dtype=float).reshape(-1, 1)
y = 2 * x[:, 0] + 1
boosted = HistGradientBoostingRegressor(max_iter=10, max_leaf_nodes=2, min_samples_leaf=1, random_state=7).fit(x, y)
print("boosting input 5", boosted.predict([[5]]).round(6).tolist())
statistical = sm.OLS(y, sm.add_constant(x)).fit()
print("statistical input 5", statistical.predict([[1, 5]]).round(6).tolist())
print("neuron", int(np.array([3]) @ np.array([2]) + 1))
vocabulary = CountVectorizer().fit(["red parcel", "blue parcel"])
print("known words", int(vocabulary.transform(["red unseen parcel"]).sum()))
