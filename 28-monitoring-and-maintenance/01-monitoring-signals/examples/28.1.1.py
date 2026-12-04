probabilities = [.2,.8,.6,.4]
labels = [0,1,1,0]
errors = [(p-y)**2 for p,y in zip(probabilities,labels)]
print([round(e,6) for e in errors])
print(round(sum(errors)/len(errors),6),"on",len(errors),"labelled cases")
