query = 4.0
baseline_mae=2.0
changed_mae={"items":query,"id":2.2}
importance={name:round(error-baseline_mae,3) for name,error in changed_mae.items()}
print(importance)
assert importance["id"]==.2
