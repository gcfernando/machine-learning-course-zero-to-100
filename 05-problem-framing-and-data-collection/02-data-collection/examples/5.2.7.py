a = [0, 0, 1, 1]
b = [0, 1, 1, 1]
disagreements = [i for i,(left,right) in enumerate(zip(a,b)) if left != right]
print(disagreements)
adjudicated = {1: {"label": 0, "reason": "one-day grace window", "guide": "v1"}}
print(adjudicated[1]["label"], adjudicated[1]["guide"])
