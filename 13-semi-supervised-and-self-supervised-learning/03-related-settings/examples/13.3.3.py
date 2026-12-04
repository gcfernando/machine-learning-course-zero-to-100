import random
training = [(1.,1.),(2.,2.)]
def fit(rows):
    w = 0.
    for x,y in rows:
        w -= .1 * 2*(w*x-y)*x
    return w
easy_first = sorted(training,key=lambda row: abs(row[1]))
random_order = training.copy()
random.Random(1).shuffle(random_order)
for order in [easy_first,random_order]:
    w = fit(order)
    print(order, round(w,6), round(abs(3.-w*3.),6))
