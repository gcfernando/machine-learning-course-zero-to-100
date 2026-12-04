batch_size = 8
batch_seconds = .04
print("ideal batch throughput",batch_size/batch_seconds)
replicas = 2
print("ideal replicas",replicas*batch_size/batch_seconds)
