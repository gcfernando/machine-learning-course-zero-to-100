chunks = [[1,2],[3,4,5]]
total = sum(sum(chunk) for chunk in chunks)
count = sum(len(chunk) for chunk in chunks)
print(total,count,total/count)
print("incorrect equal chunk mean",sum(sum(c)/len(c) for c in chunks)/len(chunks))
