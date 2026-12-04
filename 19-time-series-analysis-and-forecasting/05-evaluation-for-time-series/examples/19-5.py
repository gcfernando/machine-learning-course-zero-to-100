actual = [5, 8, 8]
errors=[abs(f-y) for f,y in zip([5,6,7],actual)]
print(sum(errors)/3)
