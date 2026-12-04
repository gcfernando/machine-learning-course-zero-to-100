parameters = 1000
bytes_per_parameter = 4
workers = 4
replicated = parameters*bytes_per_parameter
sharded = replicated/workers
print("parameter bytes per replica",replicated)
print("ideal shard bytes",sharded)
