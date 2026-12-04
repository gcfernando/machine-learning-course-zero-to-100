import numpy as np
sample_rate = 8
seconds = np.arange(8)/sample_rate
wave = np.sin(2*np.pi*seconds)
alias = np.sin(2*np.pi*7*seconds)
print(np.round(wave,6).tolist())
print(bool(np.allclose(alias,-wave,atol=1e-12)))
print("duration",len(wave)/sample_rate)
