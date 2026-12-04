import math
query = -1
coefficient=math.log(2)
log_odds=coefficient*query
odds=math.exp(log_odds)
probability=odds/(1+odds)
print(round(log_odds,4),round(odds,4),round(probability,4))
assert 0<probability<1
