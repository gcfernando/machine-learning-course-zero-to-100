before = (2.,3.)
after = (5.,3.)
seconds = .5
flow = [b-a for a,b in zip(before,after)]
camera = [2.,0.]
relative = [f-c for f,c in zip(flow,camera)]
print(flow,relative,[x/seconds for x in relative])
