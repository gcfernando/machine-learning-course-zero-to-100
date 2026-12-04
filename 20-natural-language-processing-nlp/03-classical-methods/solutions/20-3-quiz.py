from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
query = "arrived early"
training=["late parcel delay","delivery very late","on time parcel","arrived early today"]
labels=[1,1,0,0]
for classifier in [MultinomialNB(),LogisticRegression(random_state=0),LinearSVC(random_state=0)]:
    model=make_pipeline(TfidfVectorizer(),classifier).fit(training,labels)
    print(type(classifier).__name__,int(model.predict([query])[0]))
