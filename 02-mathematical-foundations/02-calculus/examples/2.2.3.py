from scipy.integrate import quad
probability, error = quad(lambda x: .5, 0, 1)
expectation, _ = quad(lambda x: x * .5, 0, 2)
print(round(probability, 6), round(expectation, 6))
assert abs(probability - .5) < 1e-12
assert abs(expectation - 1) < 1e-12
