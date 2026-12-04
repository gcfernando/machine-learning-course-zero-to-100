rows=[(1,False),(5,True),(8,True)]
print([[int((x>=t)!=y) for x,y in rows] for t in [4,6]])
