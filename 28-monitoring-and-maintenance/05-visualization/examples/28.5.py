days = [0,1,2]
known = [0,4,5]
total = 6
for day,count in zip(days,known):
    print(day,count,total-count,round(count/total,6))
