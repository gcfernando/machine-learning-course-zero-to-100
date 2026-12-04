from itertools import product
samples = list(product([0,1],repeat=4))
covered = sum(abs(sum(s)/4-0.5)<=0.25 for s in samples)
print(covered, len(samples), covered/len(samples))
