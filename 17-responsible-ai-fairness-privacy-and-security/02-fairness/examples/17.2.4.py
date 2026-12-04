slices = {"A/north":(0,1),"A/south":(3,9),"B/north":(1,2),"B/south":(2,8)}
for name,(errors,total) in slices.items():
    print(name, errors,total,round(errors/total,6))
