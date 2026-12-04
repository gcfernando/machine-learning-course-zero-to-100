rows=[(1,False),(3,True),(4,True)]
print([sum((x>=t)!=y for x,y in rows) for t in [2,4]])
