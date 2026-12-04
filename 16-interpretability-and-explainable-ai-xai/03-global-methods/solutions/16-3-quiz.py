query = 1
reference=[(0,0),(1,1),(2,2)]
predictions=[query+x2 for x1,x2 in reference]
print(predictions)
print(sum(predictions)/len(predictions))
print("observed relation x1=x2",all(query==x2 for x1,x2 in reference))
