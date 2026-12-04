rows=[("M",.4),("L",.4)]
print([x[0] for x in sorted(rows,key=lambda r:(-r[1],r[0]))[:1]])
