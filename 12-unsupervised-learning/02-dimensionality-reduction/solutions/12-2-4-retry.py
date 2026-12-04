from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
query = [2,1]
X=[[0,0],[0,1],[1,0],[1,2],[3,0],[3,1],[4,0],[4,2]]
y=[0,0,0,0,1,1,1,1]
model=LinearDiscriminantAnalysis(n_components=1).fit(X,y)
print(model.transform([query]).shape)
print(model.predict([query]).tolist())
assert len(set(y))-1==1
