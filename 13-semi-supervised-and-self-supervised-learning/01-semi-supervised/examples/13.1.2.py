probabilities = [[.95,.05],[.6,.4],[.1,.9]]
threshold = .9
selected = [(i,max(range(len(p)),key=p.__getitem__)) for i,p in enumerate(probabilities) if max(p)>=threshold]
print(selected)
