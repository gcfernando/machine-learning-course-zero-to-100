import math
H = lambda ps: -sum(p*math.log2(p) for p in ps if p)
joint = [[.25, .25], [.25, .25]]
route = [sum(row) for row in joint]
conditional = sum(r*H([v/r for v in row]) for r,row in zip(route,joint))
print(H([v for row in joint for v in row]), conditional, H([.5,.5])-conditional)
print("JS bits", H([.5,.5]) - .5*H([1.,0.]) - .5*H([0.,1.]))
