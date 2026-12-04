truth = [0,1,1,0]
leaky_feature = truth.copy()
leaky_prediction = leaky_feature
print("INVALID demonstration correct", sum(a==b for a,b in zip(truth,leaky_prediction)), "of", len(truth))
allowed = {"items", "prior_contacts"}
assert "delivery_status" not in allowed
