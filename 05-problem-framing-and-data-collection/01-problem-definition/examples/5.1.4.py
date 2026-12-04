deadline_ms = 100
measured_ms = [30, 45, 80, 120]
violations = [value for value in measured_ms if value > deadline_ms]
print(violations)
print("serial capacity", 1/.05)
