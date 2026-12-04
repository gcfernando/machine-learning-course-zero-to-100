import math
positive_similarity = 1.
negative_similarity = 0.
temperature = 1.
p = math.exp(positive_similarity/temperature)/(math.exp(positive_similarity/temperature)+math.exp(negative_similarity/temperature))
print(round(p,6), round(-math.log(p),6))
