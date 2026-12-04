alpha = 0.4
import math
scores=[1,2,2,4]
rank=math.ceil((len(scores)+1)*(1-alpha))
print(scores[rank-1] if rank<=len(scores) else float('inf'))
