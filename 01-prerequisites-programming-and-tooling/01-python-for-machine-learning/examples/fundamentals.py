def add_counts(counts):
    total = 0
    for count in counts:
        total = total + count
    return total

counts = [2, 4, 6]
record = {"order_id": "P1", "items": counts[0]}
print(record["order_id"], record["items"])
print(add_counts(counts))
review = []
for count in counts:
    if count >= 4:
        review.append(count)
print(review)
