from statistics import mean, median, pstdev, quantiles
readings = [10, 15, 20, 1000]
center = mean(readings)
spread = pstdev(readings)
z = (1000 - center) / spread
middle = median(readings)
mad = median([abs(value - middle) for value in readings])
modified_z = 0.6745 * (1000 - middle) / mad
q1, _, q3 = quantiles(readings, method="inclusive")
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
print("mean", center, "z", round(z, 3), "flag", abs(z) > 3)
print("median", middle, "MAD", mad, "modified", round(modified_z, 3))
print("quartiles", q1, q3, "fences", lower, upper)
print("IQR flag", 1000 < lower or 1000 > upper)
