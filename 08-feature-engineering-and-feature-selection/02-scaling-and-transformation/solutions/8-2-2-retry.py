from sklearn.preprocessing import StandardScaler
query = 100
scaler=StandardScaler().fit([[40],[60]])
print(scaler.mean_.tolist(),scaler.scale_.tolist())
print(float(scaler.transform([[query]])[0,0]))
constant=StandardScaler().fit([[5],[5]])
print(constant.transform([[5],[6]]).ravel().tolist())
assert scaler.mean_[0]==50 and scaler.scale_[0]==10
