"""Pick a threshold using training rows, then freeze it."""
training_rows = [(2, False), (3, False), (4, True), (5, False)]
best_threshold = 3
best_correct = -1
scores = []
for threshold in [3, 4, 5]:
    correct = 0
    for item_count, was_late in training_rows:
        prediction = item_count >= threshold
        if prediction == was_late:
            correct = correct + 1
    print(threshold, correct)
    scores.append(correct)
    if correct > best_correct:
        best_correct = correct
        best_threshold = threshold
assert scores == [2, 3, 2]
assert best_threshold == 4
assert best_correct == 3
# Evaluation begins only after the threshold is fixed above.
evaluation_rows = [(2, False), (5, False), (6, True)]
evaluation_predictions = []
evaluation_correct = 0
for item_count, was_late in evaluation_rows:
    prediction = item_count >= best_threshold
    evaluation_predictions.append(prediction)
    if prediction == was_late:
        evaluation_correct = evaluation_correct + 1
assert evaluation_predictions == [False, True, True]
assert evaluation_correct == 2
print("Chosen threshold:", best_threshold)
print("Evaluation correct:", evaluation_correct, "of", len(evaluation_rows))
