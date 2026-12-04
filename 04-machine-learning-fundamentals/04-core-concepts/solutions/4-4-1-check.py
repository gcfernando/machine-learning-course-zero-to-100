rows=[(2,False),(3,True),(7,True)]
print([[int((x>=t)!=y) for x,y in rows] for t in [3,5]])
