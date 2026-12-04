weak_probability = .95
strong_probability = .8
threshold = .9
consistency = (weak_probability-strong_probability)**2
print(round(consistency,6), weak_probability>=threshold)
teacher = .9*.7 + .1*.9
print(round(teacher,6))
