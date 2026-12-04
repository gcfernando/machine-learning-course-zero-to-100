import numpy as np
images = [np.zeros((2,2)),np.full((2,2),255)]
threshold = 127
for image in images:
    print(float(image.mean()),int(image.mean()>threshold))
