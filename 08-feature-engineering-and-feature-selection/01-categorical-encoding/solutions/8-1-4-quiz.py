from collections import Counter
query = "south"
training=["north","north","south","west"]
counts=Counter(training)
frequency=counts[query]/len(training)
group=query if counts[query]>=2 else "Other"
print(counts[query],frequency,group)
assert counts["north"]==2
