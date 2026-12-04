incident = {"schema_ok":True,"drift_alert":True,"confirmed_harm":False}
if not incident["schema_ok"]:
    action = "reject inputs and investigate pipeline"
elif incident["confirmed_harm"]:
    action = "activate approved fallback and review rollback"
elif incident["drift_alert"]:
    action = "investigate; await valid outcome evidence"
else:
    action = "continue monitoring"
print(action)
