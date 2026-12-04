counts = [3, 1]
tp,fn=counts
print(tp/(tp+fn) if tp+fn else 'undefined')
