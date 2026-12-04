snapshots = [(0,0,5),(16,35,96),(26,96,96)]
for day,known,total in snapshots:
    decision = "await labels" if known==0 else "evaluate labelled subset; report coverage"
    print(day,known,total-known,decision)
