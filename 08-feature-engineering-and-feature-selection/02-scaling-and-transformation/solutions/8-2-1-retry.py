from sklearn.preprocessing import MinMaxScaler
query = 180
plain=MinMaxScaler().fit([[20],[100]])
clipped=MinMaxScaler(clip=True).fit([[20],[100]])
a=plain.transform([[query]])
b=clipped.transform([[query]])
print(round(float(a[0,0]),3),round(float(b[0,0]),3))
print(float(clipped.inverse_transform(b)[0,0]))
constant=MinMaxScaler().fit([[5],[5]])
print(constant.transform([[5],[6]]).ravel().tolist())
assert constant.transform([[5]])[0,0]==0
