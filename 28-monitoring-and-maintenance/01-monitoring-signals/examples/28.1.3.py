latencies = [20,30,50,150]
deadline = 100
print(sum(t<=deadline for t in latencies),len(latencies))
print("throughput",len(latencies)/2,"requests per second over2seconds")
