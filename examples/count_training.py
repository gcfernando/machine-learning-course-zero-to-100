training_rows = [(2, False), (3, False), (4, True), (5, False)]
correct = 0
for items, was_late in training_rows:
    prediction = items >= 4
    if prediction == was_late:
        correct = correct + 1
print(correct)
