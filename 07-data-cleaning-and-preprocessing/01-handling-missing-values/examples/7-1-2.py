for shift,values in [('day',[2,3]),('night',[None,5])]:
    print(shift, values.count(None)/len(values))
