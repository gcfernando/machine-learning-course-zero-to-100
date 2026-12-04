import unicodedata
raw = 'NOT late'
tokens = unicodedata.normalize('NFC',raw).lower().split()
print(tokens)
print(tokens.count('late'))
