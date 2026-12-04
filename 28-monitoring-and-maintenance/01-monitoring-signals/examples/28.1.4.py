ledger = {f"P{i}":.5 for i in range(6)}
arrivals = [("P0",1,10),("P1",0,10),("P2",1,11),("P3",0,11),("P4",1,12),("P0",1,10),("unknown",0,10)]
for cutoff in [11,12]:
    seen = {}
    unmatched = []
    for key,label,day in arrivals:
        if day<=cutoff:
            if key not in ledger:
                unmatched.append(key)
                continue
            if key in seen:
                assert seen[key]==label
            seen[key]=label
    print(cutoff,len(seen),len(ledger)-len(seen),unmatched)
