import numpy as np
image = np.array([[0,64],[128,255]],dtype=np.uint8)
print(image.shape, image.dtype)
print(np.round(image.astype(np.float32)/255,6).tolist())
print("horizontal change", (image.astype(int)[:,1]-image.astype(int)[:,0]).tolist())
