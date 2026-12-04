import math
w, h = 5., .1
loss = lambda value: (value - 3) ** 2
slope = (loss(w + h) - loss(w - h)) / (2 * h)
print(round(loss(w + h), 6), round(loss(w - h), 6), round(slope, 6))
s = 1 / (1 + math.exp(-w))
print(round(s * (1 - s), 6))
assert abs(slope - 2 * (w - 3)) < 1e-10
