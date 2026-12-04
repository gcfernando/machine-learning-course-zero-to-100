import numpy as np
image = np.array([[1,2,3,4],[5,6,7,8]])
box = [0,0,2,2]
width = image.shape[1]
flipped_box = [width-box[2],box[1],width-box[0],box[3]]
print(image[:,::-1].tolist())
print(flipped_box)
