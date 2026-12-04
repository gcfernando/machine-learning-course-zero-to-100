from sklearn.tree import DecisionTreeRegressor
query = [2,2]
X=[[0,0],[1,1],[2,2],[3,3]];y=[0,2,4,6]
for seed in [0,1,2]:
    model=DecisionTreeRegressor(max_depth=1,random_state=seed).fit(X,y)
    print(seed,model.feature_importances_.tolist(),model.predict([query]).tolist())
