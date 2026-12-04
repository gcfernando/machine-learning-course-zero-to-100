query = (0,3,"PER")
gold={(0,8,"PER")}
predicted={query}
tp=len(gold&predicted)
precision=tp/len(predicted) if predicted else None
recall=tp/len(gold) if gold else None
f1=2*precision*recall/(precision+recall) if precision is not None and recall is not None and precision+recall else 0.0
print(tp,len(predicted)-tp,len(gold)-tp)
print(precision,recall,f1)
tokens=[(0,3),(4,8),(9,12),(13,17)]
actual=["B-PER","I-PER","O","O"]
a,b,kind=query
labels=[("B-"+kind if start==a else "I-"+kind) if a<=start and end<=b else "O" for start,end in tokens]
print(sum(x==y for x,y in zip(actual,labels))/len(tokens))
