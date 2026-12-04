pixels = [[10,20,30],[0,255,90]]
print(len(pixels),len(pixels[0]))
print(all(0<=v<=255 for row in pixels for v in row))
