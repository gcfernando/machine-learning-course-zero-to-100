from sklearn.covariance import EmpiricalCovariance
query = [.5,.5]
training=[[0,0],[0,1],[1,0],[1,1],[.5,.4]]
model=EmpiricalCovariance().fit(training)
print(round(float(model.mahalanobis([query])[0]),4))
print(model.location_.round(3).tolist())
assert model.covariance_.shape==(2,2)
