w = 0.
rate = .25
for step in range(4):
    print(step, round(w, 6), round((w-3)**2, 6))
    w = w - rate * 2*(w-3)
newton = 0. - (2*(0.-3))/2
print("Newton", newton)
