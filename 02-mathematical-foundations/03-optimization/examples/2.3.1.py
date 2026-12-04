import math
print([round(math.exp(-w), 6) for w in [0, 1, 2, 5]])
print([0 for w in [0., .5, 1.]])
saddle = lambda a, b: a*a - b*b
print(saddle(0, 0), saddle(1, 0), saddle(0, 1))
