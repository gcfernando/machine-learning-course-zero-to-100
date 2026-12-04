candidates = [1., 2., 3., 4.]
losses = [(w, (w-3)**2) for w in candidates]
print(losses)
feasible = [(w, value) for w, value in losses if w <= 2]
print(min(feasible, key=lambda pair: pair[1]))
