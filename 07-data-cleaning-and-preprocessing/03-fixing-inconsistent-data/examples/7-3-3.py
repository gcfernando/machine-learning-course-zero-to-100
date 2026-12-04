trips = [('A',2,5),('B',8,6)]
for key,start,end in trips:
    print(key,'accept' if end>=start else 'end_before_start')
