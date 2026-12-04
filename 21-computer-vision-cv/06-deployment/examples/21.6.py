import numpy as np
pixel = np.array([128],dtype=np.uint8)
normalized = pixel.astype(np.float32)/255
scale, zero_point = 1/255,0
quantized = np.clip(np.round(normalized/scale)+zero_point,0,255).astype(np.uint8)
restored = (quantized.astype(float)-zero_point)*scale
print(quantized.tolist(),np.round(restored,6).tolist())
assert np.allclose(restored,normalized,atol=1/255)
