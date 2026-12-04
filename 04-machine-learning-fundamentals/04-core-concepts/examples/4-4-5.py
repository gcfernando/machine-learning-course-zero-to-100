p = 0.30
for false_alarm, miss in [(1, 4), (4, 1)]:
    alert_risk = (1-p) * false_alarm
    no_alert_risk = p * miss
    print(round(alert_risk, 2), round(no_alert_risk, 2))
labels = [1, 0, 0]
print(sum(y == 0 for y in labels), sum(y == 1 for y in labels))
