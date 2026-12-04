from statistics import median
replacement = median([2,4,9])
later = [None,100]
print([replacement if x is None else x for x in later])
