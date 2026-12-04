import numpy as np
a, b = 1., 2.
g = np.array([2*a, 6*b])
H = np.diag([2., 6.])
step = np.array([.1, -.1])
base = a*a + 3*b*b
linear = base + g @ step
second = linear + .5 * step @ H @ step
actual = (a + step[0])**2 + 3*(b + step[1])**2
print(g.tolist(), round(linear, 6), round(second, 6), round(actual, 6))
assert np.isclose(second, actual)
