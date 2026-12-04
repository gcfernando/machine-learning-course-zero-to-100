case = {"id":"fictional-1","decision":"review","owner":"operations","appeal":"open"}
required = {"id","decision","owner","appeal"}
print(required <= case.keys())
print(case["owner"], case["appeal"])
assert case["owner"] and case["appeal"]
