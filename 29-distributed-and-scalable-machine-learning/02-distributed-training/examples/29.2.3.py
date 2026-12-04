trials = [{"id":"A","development":.7},{"id":"B","development":.8},{"id":"C","development":.8}]
chosen = sorted(trials,key=lambda row:(-row["development"],row["id"]))[0]
print(chosen["id"],chosen["development"])
assert "final_test" not in chosen
