cutoff = 10
prices = [("p1", 8, 12, 100), ("p2", 9, 9, 110)]
eligible = [row for row in prices if row[1] <= cutoff and row[2] <= cutoff]
latest = max(eligible, key=lambda row: row[1])
print(latest[0], latest[3])
seen = {}
for event in [prices[1], prices[1]]:
    if event[0] in seen:
        assert seen[event[0]] == event
    seen[event[0]] = event
print("unique ingested", len(seen))
