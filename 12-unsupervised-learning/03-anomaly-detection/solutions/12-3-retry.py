from sklearn.ensemble import IsolationForest
query = 25
model=IsolationForest(random_state=7,contamination=.2).fit([[10],[12],[14],[16],[18]])
print(round(float(model.decision_function([[query]])[0]),4))
print(int(model.predict([[query]])[0]))
