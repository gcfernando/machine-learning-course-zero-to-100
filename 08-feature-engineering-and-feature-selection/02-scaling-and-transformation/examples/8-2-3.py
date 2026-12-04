import math
query = 100
if query<=-1:
    raise ValueError("log1p needs x greater than -1")
print(round(math.log1p(query),3))
print(round(math.log10(query+1),3))
print(round(math.expm1(math.log1p(query)),6))
assert abs(math.expm1(math.log1p(query))-query)<1e-8
