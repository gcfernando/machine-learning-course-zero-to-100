from sklearn.model_selection import GroupKFold, TimeSeriesSplit
groups = ["A","A","B","B","C","C"]
for train, valid in GroupKFold(n_splits=3).split(range(6),groups=groups):
    assert {groups[i] for i in train}.isdisjoint(groups[i] for i in valid)
    print("groups", len(train), len(valid))
for train, valid in TimeSeriesSplit(n_splits=2, gap=1).split(range(6)):
    assert max(train)+1 < min(valid)
    print("time", train.tolist(), valid.tolist())
