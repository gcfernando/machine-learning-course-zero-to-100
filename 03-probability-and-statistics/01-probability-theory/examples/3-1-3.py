from itertools import product
trials = list(product([0, 1], repeat=3))
hits = sum(sum(row)==2 for row in trials)
print(hits, len(trials))
print(hits / len(trials))
