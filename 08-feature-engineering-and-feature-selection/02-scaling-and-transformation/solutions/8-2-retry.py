from sklearn.preprocessing import MinMaxScaler
query = 120
scaler=MinMaxScaler().fit([[20],[100]])
print(round(float(scaler.transform([[query]])[0,0]),3))
print(scaler.data_min_.tolist(),scaler.data_max_.tolist())
assert scaler.data_min_[0]==20 and scaler.data_max_[0]==100
