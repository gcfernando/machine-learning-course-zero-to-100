query = [0,0,1,1]
labels=query
folds=[[0,1],[2,3]]
encoded=[None]*4
for held in folds:
    fitting=[i for i in range(4) if i not in held]
    mean=sum(labels[i] for i in fitting)/len(fitting)
    for i in held:
        encoded[i]=mean
print(encoded)
training_mean=sum(labels)/len(labels)
print(training_mean)
assert all(v is not None for v in encoded)
