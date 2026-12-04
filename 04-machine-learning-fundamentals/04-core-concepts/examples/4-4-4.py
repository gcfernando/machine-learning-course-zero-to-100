stored = [(1, 2), (3, 6), (7, 14)]
query = 4
nearest = min(stored, key=lambda row: (abs(row[0]-query), row[0]))
print(nearest[1])
print(2 * query)
late_red = 0.25 * 0.8
on_time_red = 0.75 * 0.2
print(round(late_red / (late_red + on_time_red), 3))
