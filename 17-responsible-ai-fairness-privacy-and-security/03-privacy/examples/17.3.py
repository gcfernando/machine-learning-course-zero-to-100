import math
truthful_probability = .75
ratio = truthful_probability/(1-truthful_probability)
epsilon = math.log(ratio)
print(ratio, round(epsilon,6))
print("two independent releases basic bound",round(2*epsilon,6))
