query = [2,3]
x1,x2=query
f=lambda a,b:a*b+a
baseline=f(0,0)
phi1=.5*((f(x1,0)-baseline)+(f(x1,x2)-f(0,x2)))
phi2=.5*((f(0,x2)-baseline)+(f(x1,x2)-f(x1,0)))
print(baseline,phi1,phi2,f(x1,x2))
assert abs(baseline+phi1+phi2-f(x1,x2))<1e-12
