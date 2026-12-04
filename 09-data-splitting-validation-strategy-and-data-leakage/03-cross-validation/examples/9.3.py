from sklearn.model_selection import KFold
seen = []
for train, valid in KFold(n_splits=3).split(range(6)):
    print(train.tolist(), valid.tolist())
    assert set(train).isdisjoint(valid)
    seen.extend(valid.tolist())
assert sorted(seen) == list(range(6))
