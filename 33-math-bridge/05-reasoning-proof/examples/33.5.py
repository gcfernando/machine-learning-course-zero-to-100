values = range(1,6)
counterexamples = [n for n in values if n*n % 2 != 0]
print(counterexamples)
print("converse counterexample",6%2==0,6%4==0)
