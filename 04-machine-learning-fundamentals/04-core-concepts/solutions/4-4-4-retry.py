pairs=[(1,2),(3,6),(7,14)]
print(min(pairs,key=lambda r:(abs(r[0]-6),r[0]))[1])
print(2*6)
