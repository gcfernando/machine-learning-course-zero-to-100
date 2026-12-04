training = [("A",0),("B",1)]
lookup = dict(training)
seen_validation = [("A",0),("B",1)]
new_validation = [("C",1),("D",0)]
print("shared identities", sum(lookup.get(k,0)==y for k,y in seen_validation), "of", len(seen_validation))
print("new identities", sum(lookup.get(k,0)==y for k,y in new_validation), "of", len(new_validation))
