counts = {"A": (3,1,1,3), "B": (1,1,3,3)}
for group,(tp,fp,fn,tn) in counts.items():
    print(group,"TPR",tp/(tp+fn),"FPR",fp/(fp+tn),"PPV",tp/(tp+fp))
