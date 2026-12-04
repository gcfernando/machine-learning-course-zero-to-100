from statistics import mean, median, mode
times = [2, 2, 3, 4, 19]
center = median(times)
print(mean(times), center, mode(times))
print(max(times)-min(times), median(abs(x-center) for x in times))
