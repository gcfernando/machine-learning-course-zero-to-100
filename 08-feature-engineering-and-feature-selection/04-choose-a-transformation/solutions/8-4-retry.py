from sklearn.preprocessing import MinMaxScaler
query = -20
plain=MinMaxScaler().fit([[20],[100]])
bounded=MinMaxScaler(clip=True).fit([[20],[100]])
print(round(float(plain.transform([[query]])[0,0]),3))
value=float(bounded.transform([[query]])[0,0])
print(round(value,3))
assert 0<=value<=1
