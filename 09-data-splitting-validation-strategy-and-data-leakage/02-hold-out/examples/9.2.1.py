total = 100
counts = [int(total*.6), int(total*.2)]
counts.append(total-sum(counts))
print(counts)
print("one final error changes rate by", 100/counts[-1], "percentage points")
