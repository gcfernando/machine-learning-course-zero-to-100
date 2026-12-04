from sklearn.linear_model import LinearRegression
features = [[0.,0.],[1.,0.],[0.,1.],[1.,1.]]
y = [0.,1.,1.,2.]
head = LinearRegression().fit(features,y)
print(head.coef_.round(6).tolist())
print(round(float(head.predict([[2.,1.]])[0]),6))
