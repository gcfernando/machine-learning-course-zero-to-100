keep = 4
assert isinstance(keep,int) and 0 <= keep <= 4
correct=[1,1,0,1][:keep]
risk = round(1-sum(correct)/keep,3) if keep else None
print(keep/4,risk)
