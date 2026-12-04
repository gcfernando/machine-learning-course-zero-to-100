scores = {"A": .9, "B": .51, "C": .2}
query = min(scores,key=lambda key: abs(scores[key]-.5))
print(query)
known = {"P1": "positive", "U1": "unlabeled"}
print(known["U1"])
