import numpy as np
w = np.array([1.])
x, y = 2., 3.
def loss(weight):
    return float((weight[0] * x - y)**2)
gradient = 2 * (w*x-y) * x
assert gradient.shape == w.shape
print(loss(w), gradient.tolist())
for h in [.1, 1e-4, 1e-8]:
    numeric = (loss(w+h)-loss(w-h))/(2*h)
    print(h, round(numeric, 6))
    assert np.isclose(numeric, gradient[0], rtol=1e-6, atol=1e-6)
