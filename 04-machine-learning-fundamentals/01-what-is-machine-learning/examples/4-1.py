training = [(1, False), (2, False), (4, True), (5, True)]
for cutoff in [3, 5]:
    mistakes = sum((count >= cutoff) != late for count, late in training)
    print(cutoff, mistakes)
chosen = 3
evaluation = [(3, True), (6, True)]
print(sum((count >= chosen) != late for count, late in evaluation))
