import numpy as np
from PIL import Image
rgb = np.array([[[255,0,0],[0,255,0]]],dtype=np.uint8)
gray = np.array(Image.fromarray(rgb).convert("L"))
print(rgb.shape, gray.shape)
print(gray.tolist())
