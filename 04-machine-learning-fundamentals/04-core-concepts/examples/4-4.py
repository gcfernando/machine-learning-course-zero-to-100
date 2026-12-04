training = [2, 4, 6]
for guess in [4, 6]:
    errors = [abs(y - guess) for y in training]
    print(guess, sum(errors), len(errors))
chosen = 4
print(abs(5 - chosen))
