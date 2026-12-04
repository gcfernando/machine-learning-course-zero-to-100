day = 3
intervals=[(0,3),(2,5),(3,4)]
print(sum(entry<day<=exit for entry,exit in intervals))
