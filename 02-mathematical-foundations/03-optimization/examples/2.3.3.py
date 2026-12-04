x, y, multiplier = .5, .5, -1.
print(x+y, x*x+y*y)
print(2*x+multiplier, 2*y+multiplier)
assert abs(x+y-1) < 1e-12
assert abs(2*x+multiplier) < 1e-12
