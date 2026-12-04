query = (1,1)
items,express=query
contributions=[1,2*items,3*express]
print(contributions)
print(sum(contributions))
assert express in [0,1]
