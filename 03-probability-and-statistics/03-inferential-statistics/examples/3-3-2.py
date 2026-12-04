from math import comb
n = 5
improvements = 5
p = sum(comb(n,k) for k in range(improvements,n+1))/2**n
print(p)
