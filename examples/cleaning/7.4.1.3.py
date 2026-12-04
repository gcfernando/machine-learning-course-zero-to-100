from sklearn.ensemble import IsolationForest
training = [[10], [12], [14], [16], [18]]
detector = IsolationForest(random_state=7, n_estimators=100, contamination=0.1)
detector.fit(training)
later = [[14], [40]]
print(detector.predict(later).tolist())
print([round(value, 3) for value in detector.decision_function(later)])
