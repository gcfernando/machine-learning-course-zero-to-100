rows=[(2,False),(4,True),(6,True)]
print([sum((x>=t)!=y for x,y in rows) for t in [3,5]])
