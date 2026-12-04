targets = [2, 4, 6, 8]
from statistics import mean
out = [mean(targets[2:])]*2 + [mean(targets[:2])]*2
print(out)
