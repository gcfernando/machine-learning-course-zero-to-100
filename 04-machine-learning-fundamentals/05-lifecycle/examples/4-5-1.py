candidates = [("A", .9), ("B", .7), ("C", .7), ("D", .2)]
capacity = 3
ordered = sorted(candidates, key=lambda row: (-row[1], row[0]))
print([row[0] for row in ordered[:capacity]])
print(len(ordered[:capacity]))
