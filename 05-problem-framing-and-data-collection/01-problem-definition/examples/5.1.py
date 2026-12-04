scores = [("A", .2), ("B", .8), ("C", .5)]
capacity = 2
queue = sorted(scores, key=lambda row: (-row[1], row[0]))[:capacity]
print([order for order, score in queue])
