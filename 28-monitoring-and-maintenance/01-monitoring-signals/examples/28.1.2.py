reference = [1.,2.,3.,4.]
current = [2.,3.,4.,5.]
mean = lambda values:sum(values)/len(values)
print(mean(reference),mean(current),mean(current)-mean(reference))
