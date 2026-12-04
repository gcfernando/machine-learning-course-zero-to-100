estimate = 5.
for value in [4., estimate, 6.]:
    print(value, (value - 3) ** 2)
print("local slope", 2 * (estimate - 3))
