actual = [2, 3, 4, 3]
print(sum(abs(v-3) for v in actual)/len(actual))
