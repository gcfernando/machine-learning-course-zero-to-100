stream = [0.,0.,10.,10.]
mean, count = 0., 0
errors = []
for truth in stream:
    prediction = mean
    errors.append(abs(truth-prediction))
    count += 1
    mean += (truth-mean)/count
print([round(e,6) for e in errors])
print(round(sum(errors)/len(errors),6))
