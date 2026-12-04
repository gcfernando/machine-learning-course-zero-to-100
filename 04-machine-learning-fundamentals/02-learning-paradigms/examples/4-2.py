outcomes = [False, True, None, None]
print(sum(value is not None for value in outcomes))
print(sum(value is None for value in outcomes))
words = ["deliver", "the", "parcel"]
print(words[1])
