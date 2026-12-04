from itertools import product
from statistics import pvariance
for n in [1, 4]:
    means = [sum(x)/n for x in product([0,1],repeat=n)]
    print(n, pvariance(means))
