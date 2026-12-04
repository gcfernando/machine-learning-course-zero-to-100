from sklearn.model_selection import train_test_split
ids = list(range(10))
train, test = train_test_split(ids, test_size=2, random_state=7)
print(sorted(train), sorted(test))
assert set(train).isdisjoint(test)
assert set(train) | set(test) == set(ids)
