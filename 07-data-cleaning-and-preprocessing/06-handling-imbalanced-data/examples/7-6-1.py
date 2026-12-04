from sklearn.dummy import DummyClassifier
for y in [[1]*2+[0]*18,[1]*18+[0]*18]:
    model = DummyClassifier(strategy='prior').fit([[0]]*len(y),y)
    print(model.predict_proba([[0]])[0,1])
