errors = [1,3]
counts = [5,5]
mix = [.9,.1]
rates = [e/n for e,n in zip(errors,counts)]
print("sample", sum(errors), "/", sum(counts), "=", sum(errors)/sum(counts))
print("group counts", counts, "weighted denominator", sum(mix))
print("population", round(sum(w*r for w,r in zip(mix,rates)), 6))
