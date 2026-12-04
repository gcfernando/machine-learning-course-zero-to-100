rates = [1/4, 3/4]
weights = [0.8, 0.2]
print(sum(rates)/2)
print(round(sum(r*w for r,w in zip(rates,weights)), 2))
