from sklearn.semi_supervised import LabelSpreading
X = [[0.],[.1],[9.9],[10.]]
y = [0,-1,-1,1]
model = LabelSpreading(kernel="rbf", gamma=1).fit(X,y)
print(model.transduction_.tolist())
print(model.predict([[.2],[9.8]]).tolist())
