"""Five synthetic orders. Run from the course root."""
orders = [("A", 1, "No"), ("B", 2, "No"), ("C", 3, "Yes"), ("D", 4, "No"), ("E", 5, "Yes")]
correct = 0
predictions = []
for order, items, observed in orders:
    prediction = "No"
    if items >= 3:
        prediction = "Yes"
    predictions.append(prediction)
    print(order, items, prediction, observed)
    if prediction == observed:
        correct = correct + 1
print("Correct:", correct, "of", len(orders))
assert predictions == ["No", "No", "Yes", "Yes", "Yes"]
assert correct == 4
