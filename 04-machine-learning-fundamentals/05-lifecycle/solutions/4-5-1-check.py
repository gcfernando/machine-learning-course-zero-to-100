rows=[("Z",.6),("Y",.8),("X",.6)]
print([x[0] for x in sorted(rows,key=lambda r:(-r[1],r[0]))[:2]])
