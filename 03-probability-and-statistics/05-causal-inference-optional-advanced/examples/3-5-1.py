groups = {'day':[1,1,1,1], 'night':[0,0,0,0]}
for shift,assignments in groups.items():
    print(shift, len(set(assignments))==2)
