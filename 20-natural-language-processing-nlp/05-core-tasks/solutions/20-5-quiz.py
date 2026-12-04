import re
query = "Noah Reed met Beta"
pattern=re.compile(r"([A-Z][a-z]+ [A-Z][a-z]+) met ([A-Z][a-z]+)")
match=pattern.search(query)
if not match:
    print([])
else:
    entities=[(match.start(1),match.end(1),"PER"),(match.start(2),match.end(2),"ORG")]
    print(entities)
    print([query[a:b] for a,b,kind in entities])
    assert all(0<=a<b<=len(query) for a,b,kind in entities)
