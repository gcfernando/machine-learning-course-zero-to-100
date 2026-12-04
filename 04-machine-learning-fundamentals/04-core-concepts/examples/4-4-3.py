labelings = [(0, 0), (0, 1), (1, 0), (1, 1)]
print([pair for pair in labelings if pair[0] == 0])
for dimensions in [1, 2, 6]:
    print(dimensions, 10 ** dimensions)
