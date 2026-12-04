candidate = {"contract_ok":True,"utility_gain":2.,"latency_ms":80}
promote = candidate["contract_ok"] and candidate["utility_gain"]>=1 and candidate["latency_ms"]<=100
print(promote)
