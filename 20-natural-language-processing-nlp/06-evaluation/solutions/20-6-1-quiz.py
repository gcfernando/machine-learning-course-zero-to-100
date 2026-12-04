query = 10
train_sources={"train-en-a","train-sv-b"}
evaluation=[("eval-en-c","en",4,1),("eval-en-d","en",9,0),("eval-sv-e","sv",3,1),("eval-sv-f","sv",12,0)]
assert train_sources.isdisjoint(row[0] for row in evaluation)
for language in ["en","sv"]:
    rows=[r for r in evaluation if r[1]==language]
    print(language,sum(r[3] for r in rows),len(rows))
short=[r for r in evaluation if r[2]<=query]
print("short",sum(r[3] for r in short),len(short))
subword_offsets=[(0,3),(4,6),(6,8)]
print(min(a for a,b in subword_offsets),max(b for a,b in subword_offsets))
