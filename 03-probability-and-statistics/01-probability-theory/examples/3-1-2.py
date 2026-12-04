counts = [0, 0, 1, 3]
average = sum(counts) / len(counts)
print(average)
print(sum(x <= 1 for x in counts) / len(counts))
print(sum((x-average)**2 for x in counts) / len(counts))
