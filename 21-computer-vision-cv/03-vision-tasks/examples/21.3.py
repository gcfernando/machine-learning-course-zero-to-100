import numpy as np
image = np.array([[0,0,0],[0,255,255],[0,255,255]])
mask = image > 127
rows, columns = np.where(mask)
box = [int(columns.min()),int(rows.min()),int(columns.max()+1),int(rows.max()+1)]
print(mask.astype(int).tolist())
print(box)
