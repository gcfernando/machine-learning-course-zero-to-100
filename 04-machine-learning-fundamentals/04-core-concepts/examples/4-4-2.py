training = {1: 2, 2: 4, 3: 6}
print(sum(abs(y - training[x]) for x, y in training.items()))
print(sum(abs(y - 2*x) for x, y in training.items()))
new_x, new_y = 4, 8
print(abs(new_y - training.get(new_x, 0)))
print(abs(new_y - 2*new_x))
