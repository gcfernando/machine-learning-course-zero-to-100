import json
query = [2,3]
f=lambda a,b:a*b+a
reports=[]
for background in [(0,0),(1,1)]:
    x1,x2=query;b1,b2=background
    base=f(b1,b2);prediction=f(x1,x2)
    phi1=.5*((f(x1,b2)-base)+(prediction-f(b1,x2)))
    phi2=.5*((f(b1,x2)-base)+(prediction-f(x1,b2)))
    residual=prediction-base-phi1-phi2
    assert abs(residual)<1e-12
    reports.append(dict(model="interaction-v1",method="two-feature-point-Shapley",input=query,background=background,scale="score points",base=base,contributions=[phi1,phi2],prediction=prediction,residual=residual,interpretation="model behavior; no causal claim"))
print(json.dumps(reports,sort_keys=True))
