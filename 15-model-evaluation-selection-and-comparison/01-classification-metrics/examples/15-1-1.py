counts = [3, 1, 2]
tp,fp,fn=counts
print(round(tp/(tp+fp),2) if tp+fp else None,round(tp/(tp+fn),2) if tp+fn else None)
