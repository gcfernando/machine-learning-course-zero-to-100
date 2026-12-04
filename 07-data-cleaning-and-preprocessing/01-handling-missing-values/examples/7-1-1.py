raw = ['?', '0', '', '4']
parsed = [None if x in ('?', '') else int(x) for x in raw]
print(parsed)
print(parsed.count(None))
