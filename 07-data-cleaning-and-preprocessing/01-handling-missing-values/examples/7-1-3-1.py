pairs = [(4,2),(5,None),(None,3)]
complete = [row for row in pairs if None not in row]
print(complete, len(complete))
