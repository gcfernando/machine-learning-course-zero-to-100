training = [2, 6]
saved_replacement = sum(training) / len(training)
print(saved_replacement)
later = [None, 100]
cleaned = [saved_replacement if x is None else x for x in later]
print(cleaned)
print(saved_replacement)
