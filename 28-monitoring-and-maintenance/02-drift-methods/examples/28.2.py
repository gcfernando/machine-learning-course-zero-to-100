from scipy.stats import ks_2samp,wasserstein_distance
reference = [0.,1.,2.,3.]
current = [1.,2.,3.,4.]
result = ks_2samp(reference,current)
print(round(result.statistic,6),round(result.pvalue,6))
print(wasserstein_distance(reference,current))
