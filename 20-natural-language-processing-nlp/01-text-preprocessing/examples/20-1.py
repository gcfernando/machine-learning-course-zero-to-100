import unicodedata,re
query = "Cafe\u0301 parcel 12!"
normalized=unicodedata.normalize("NFC",query).lower()
tokens=re.findall(r"\w+",normalized)
print(normalized.encode("unicode_escape").decode("ascii"))
print([t.encode("unicode_escape").decode("ascii") for t in tokens])
print(len(query),len(normalized))
assert unicodedata.normalize("NFC",normalized)==normalized
