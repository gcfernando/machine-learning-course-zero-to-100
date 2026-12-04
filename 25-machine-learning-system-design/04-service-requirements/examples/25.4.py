latencies_ms = [30,40,50,150]
deadline = 100
good = sum(value<=deadline for value in latencies_ms)
print(good,len(latencies_ms),good/len(latencies_ms))
print("budget for99percent",len(latencies_ms)*.01)
