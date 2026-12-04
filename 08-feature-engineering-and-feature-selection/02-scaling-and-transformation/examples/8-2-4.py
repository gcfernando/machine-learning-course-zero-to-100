from sklearn.preprocessing import RobustScaler
query = 1000
scaler=RobustScaler().fit([[10],[15],[20],[1000]])
print(scaler.center_.tolist(),scaler.scale_.tolist())
print(round(float(scaler.transform([[query]])[0,0]),4))
assert scaler.center_[0]==17.5 and scaler.scale_[0]==251.25
