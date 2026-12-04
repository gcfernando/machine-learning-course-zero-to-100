metric = {"name":"prediction_requests_total","labels":{"model":"v1","status":"ok"},"value":6}
allowed = {"model","status"}
print(set(metric["labels"])<=allowed)
assert "customer_id" not in metric["labels"]
