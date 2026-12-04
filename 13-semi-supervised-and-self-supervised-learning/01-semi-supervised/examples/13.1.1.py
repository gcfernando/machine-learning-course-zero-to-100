points = [0., .1, 9.9, 10.]
gaps = [right-left for left,right in zip(points,points[1:])]
print([round(g,6) for g in gaps])
print("largest gap index", max(range(len(gaps)),key=gaps.__getitem__))
