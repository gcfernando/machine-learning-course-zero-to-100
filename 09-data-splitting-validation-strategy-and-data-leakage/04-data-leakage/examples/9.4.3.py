cohorts = {name: list(range(start,start+96)) for name,start in [("train",0),("calibration",96),("policy",192),("final",288)]}
for role, ids in cohorts.items():
    print(role, len(ids), ids[0], ids[-1])
for left, ids in cohorts.items():
    for right, other in cohorts.items():
        if left != right:
            assert set(ids).isdisjoint(other)
