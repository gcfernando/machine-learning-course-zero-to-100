"""Evaluate expanding origins, preserving causal features at each forecast step."""
from statistics import mean
sales=[0,5,0,6,0,5,0,8,0,7,0,9,0,6]
errors={name:[] for name in ("naive","seasonal","recursive","intermittent")}
for origin in range(6,len(sales)-1):
    history=tuple(sales[:origin])
    positive=[(i,y) for i,y in enumerate(history) if y>0]
    gaps=[j-i for (i,_),(j,_) in zip(positive,positive[1:])]
    rate=mean(y for _,y in positive)/mean(gaps)
    recursive=list(history)
    for _ in range(2):
        recursive.append(mean(recursive[-2:]))
    forecasts={"naive":[history[-1]]*2,"seasonal":list(history[-2:]),
               "recursive":recursive[-2:],"intermittent":[rate]*2}
    for name,pred in forecasts.items():
        errors[name].append([abs(value-sales[origin+k]) for k,value in enumerate(pred)])
for name,rows in errors.items():
    print(name,"MAE at horizons 1 and 2",*[round(mean(col),3) for col in zip(*rows)])
assert len(errors["naive"])==7
