"""Evaluate the bundled Iris data with a fixed, stratified holdout."""
from sklearn.datasets import load_iris
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

flowers = load_iris()
train_x, test_x, train_y, test_y = train_test_split(
    flowers.data, flowers.target, stratify=flowers.target, test_size=.3, random_state=30)
print("feature names", flowers.feature_names)
print("class order", flowers.target_names.tolist(), "train/test rows", len(train_y), len(test_y))
for model in (DummyClassifier(strategy="most_frequent"),
              make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))):
    model.fit(train_x, train_y)
    predictions = model.predict(test_x)
    print(type(model).__name__, "accuracy", round(accuracy_score(test_y, predictions),3))
    print(confusion_matrix(test_y, predictions, labels=[0,1,2]))
