import numpy as np
image = np.array([1.,0.])
captions = np.array([[1.,0.],[0.,1.]])
similarities = captions @ image / (np.linalg.norm(captions,axis=1)*np.linalg.norm(image))
print(similarities.tolist())
print(int(np.argmax(similarities)))
