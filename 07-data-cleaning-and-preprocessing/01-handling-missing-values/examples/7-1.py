raw = [0, None, 4]
recorded = [x for x in raw if x is not None]
print(len(recorded), sum(recorded)/len(recorded))
