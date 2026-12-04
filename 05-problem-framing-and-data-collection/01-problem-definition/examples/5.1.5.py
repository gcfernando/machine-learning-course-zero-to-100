cutoff = 10
features = {"prior_contacts": (8, 9), "call_duration": (11, 11), "late_upload": (8, 12)}
allowed = [name for name, (event, arrival) in features.items() if event <= cutoff and arrival <= cutoff]
print(allowed)
print("outcome ends", cutoff + 7, "label arrives", cutoff + 10)
