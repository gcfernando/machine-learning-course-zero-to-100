stages = ["validate","features","predict","policy","record"]
request = {"order_id":"A","items":4}
assert isinstance(request["items"],int) and request["items"]>=0
for stage in stages:
    print(request["order_id"],stage)
