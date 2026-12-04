counts = {"predictions":6,"labels":4,"invalid_inputs":2}
print("label coverage",counts["labels"]/counts["predictions"])
print("pending",counts["predictions"]-counts["labels"])
assert counts["labels"]<=counts["predictions"]
