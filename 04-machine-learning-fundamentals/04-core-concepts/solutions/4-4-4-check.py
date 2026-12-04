pairs=[(1,2),(3,6),(7,14)]
print(min(pairs,key=lambda r:(abs(r[0]-5),r[0]))[1])
print(2*5)
pairs.append((5,11))
print(min(pairs,key=lambda r:(abs(r[0]-5),r[0]))[1])
