train = [1]*2+[0]*18
resampled = train+[1]*16
print(sum(train)/len(train),sum(resampled)/len(resampled))
