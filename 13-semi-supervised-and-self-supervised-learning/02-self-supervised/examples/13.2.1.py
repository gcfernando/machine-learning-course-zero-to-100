image = [[1,2],[3,4]]
row, column = 0, 1
target = image[row][column]
masked = [values.copy() for values in image]
masked[row][column] = None
print(masked, target)
