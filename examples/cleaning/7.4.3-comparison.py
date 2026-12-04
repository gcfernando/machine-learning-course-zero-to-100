from statistics import mean, median, quantiles
training = [10, 12, 14, 16, 18, 40]
development = [14, 16, 40]
predictions = [mean(training), mean([min(x, 30) for x in training]), median(training)]
for name, prediction in zip(["retain mean", "cap mean", "median"], predictions):
    error = mean([abs(actual - prediction) for actual in development])
    print(name, round(prediction, 3), round(error, 3))
same = [5, 5, 5, 5]
mad = median([abs(x - median(same)) for x in same])
q1, _, q3 = quantiles(same, method="inclusive")
print("MAD", mad, "IQR", q3 - q1)
if mad == 0 or q3 == q1:
    print("Zero spread: source review; no division")
