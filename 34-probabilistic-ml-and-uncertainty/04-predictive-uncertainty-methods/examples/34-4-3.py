probabilities = [0.55, 0.35, 0.1]
print([i for i,p in enumerate(probabilities) if 1-p<=0.7+1e-12])
