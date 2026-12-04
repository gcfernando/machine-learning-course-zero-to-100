pred = [3, 3, 3]
truth=[3,3,3]
print(round(sum(abs(a-b) for a,b in zip(truth,pred))/3,3))
