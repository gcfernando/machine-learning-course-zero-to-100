training = [(1,3),(4,9)]
weight = 3.5
near = min(training,key=lambda row: abs(row[0]-weight))
print(near, near[1])
