first = {('P1',2),('P2',2)}
replay = {('P1',2)}
print(sorted(first | replay))
print(len(first | replay)==len(first))
