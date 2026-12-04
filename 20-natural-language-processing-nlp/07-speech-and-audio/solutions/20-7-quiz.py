import numpy as np
query = 880
sample_rate=16000
time=np.arange(1600)/sample_rate
wave=np.sin(2*np.pi*query*time)
spectrum=np.abs(np.fft.rfft(wave))
frequencies=np.fft.rfftfreq(len(wave),1/sample_rate)
peak=float(frequencies[np.argmax(spectrum)])
print(len(wave),len(wave)/sample_rate)
print(peak,sample_rate/2)
assert 0<query<sample_rate/2 and abs(peak-query)<=10
