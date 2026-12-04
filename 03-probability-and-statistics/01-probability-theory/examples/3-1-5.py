from statistics import mean, pvariance
groups = [[2, 4], [6, 8]]
centers = [mean(g) for g in groups]
print(centers, mean(centers))
print(mean(pvariance(g) for g in groups) + pvariance(centers))
