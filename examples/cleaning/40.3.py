replacement = 4
later = [100, None]
filled = [replacement if count is None else count for count in later]
print(filled)
