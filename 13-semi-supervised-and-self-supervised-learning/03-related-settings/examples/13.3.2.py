clients = [(2,1.),(6,3.)]
weighted = sum(n*value for n,value in clients)/sum(n for n,value in clients)
equal = sum(value for n,value in clients)/len(clients)
print(weighted,equal)
print("client squared errors", [(weighted-value)**2 for n,value in clients])
