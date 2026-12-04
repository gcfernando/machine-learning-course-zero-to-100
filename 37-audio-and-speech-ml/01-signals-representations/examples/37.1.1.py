import numpy as np
from scipy.signal import stft
sample_rate = 2000
time = np.arange(2000)/sample_rate
wave = np.sin(2*np.pi*200*time)
freq,frames,spectrum = stft(wave,fs=sample_rate,nperseg=200,noverlap=100,boundary=None,padded=False)
dominant = freq[np.argmax(np.abs(spectrum).mean(axis=1))]
print(dominant,spectrum.shape)
assert abs(dominant-200)<1e-10
