predicted = [190, 220]
actual=[200,220]
print(sum(abs(a-p) for a,p in zip(actual,predicted))/2,'thousands')
