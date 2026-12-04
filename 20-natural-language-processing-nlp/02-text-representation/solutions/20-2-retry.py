import numpy as np
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer
query = "blue red parcel"
training=["red parcel","blue parcel"]
counts=CountVectorizer().fit(training)
weights=TfidfVectorizer().fit(training)
print(counts.get_feature_names_out().tolist())
print(counts.transform([query]).toarray().tolist())
print(np.round(weights.transform([query]).toarray(),4).tolist())
assert "green" not in counts.vocabulary_
