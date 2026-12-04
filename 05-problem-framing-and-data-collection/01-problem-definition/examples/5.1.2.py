records = [("A", 2, 3), ("B", 2, 4), ("C", 3, 3)]
labels = [(order, int(delivered > promised + 1)) for order, promised, delivered in records]
print(labels)
