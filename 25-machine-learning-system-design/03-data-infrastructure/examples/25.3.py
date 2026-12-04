cutoff = 10
records = [{"event":8,"arrival":9,"value":2}, {"event":9,"arrival":12,"value":5}]
known = [r for r in records if r["event"]<=cutoff and r["arrival"]<=cutoff]
selected = max(known,key=lambda r:r["event"])
print(selected["value"])
