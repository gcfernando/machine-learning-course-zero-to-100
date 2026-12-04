from sklearn.model_selection import KFold
ids = list(range(8))
for outer_train, outer_valid in KFold(n_splits=2).split(ids):
    print("outer", outer_valid.tolist())
    for inner_train, inner_valid in KFold(n_splits=2).split(outer_train):
        actual_train = outer_train[inner_train]
        actual_valid = outer_train[inner_valid]
        assert set(actual_train).isdisjoint(outer_valid)
        assert set(actual_valid).isdisjoint(outer_valid)
        print("inner", actual_train.tolist(), actual_valid.tolist())
