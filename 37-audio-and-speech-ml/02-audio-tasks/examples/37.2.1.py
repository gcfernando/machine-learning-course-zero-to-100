reference = "pack the red box".lower().split()
hypothesis = "pack red box".lower().split()
distance = [list(range(len(hypothesis)+1))]
for i, word in enumerate(reference,1):
    row = [i]
    for j, candidate in enumerate(hypothesis,1):
        row.append(min(distance[i-1][j]+1,row[j-1]+1,distance[i-1][j-1]+(word!=candidate)))
    distance.append(row)
print(distance[-1][-1],len(reference),distance[-1][-1]/len(reference))
