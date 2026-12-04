truth = [0, 1, 1, 0]
predicted = [1, 0, 1, 0]
false_positive = sum(y == 0 and p == 1 for y, p in zip(truth, predicted))
false_negative = sum(y == 1 and p == 0 for y, p in zip(truth, predicted))
print(false_positive, false_negative)
print("cost units", 2*false_positive + 8*false_negative)
