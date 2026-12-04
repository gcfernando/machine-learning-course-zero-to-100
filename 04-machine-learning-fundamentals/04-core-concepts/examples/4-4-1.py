rows = [(1, False), (4, True), (6, True)]
for cutoff in [3, 5]:
    losses = [int((x >= cutoff) != y) for x, y in rows]
    print(cutoff, losses, round(sum(losses) / len(losses), 3))
