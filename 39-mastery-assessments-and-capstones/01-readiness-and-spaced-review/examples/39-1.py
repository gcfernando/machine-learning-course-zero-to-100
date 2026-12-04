today = 5
due={'split':3,'metrics':5,'serving':8}
print(sorted(k for k,v in due.items() if v<=today))
