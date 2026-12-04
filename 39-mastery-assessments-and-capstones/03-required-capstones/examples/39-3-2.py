cutoff = 4
label_day=[2,4,7,None]
print(sum(d is not None and d<=cutoff for d in label_day),'of',len(label_day))
