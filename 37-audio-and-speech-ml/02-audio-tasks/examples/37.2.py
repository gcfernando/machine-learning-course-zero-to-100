import numpy as np
rate = 2000
time = np.arange(rate)/rate
for frequency in [200,400]:
    wave = np.sin(2*np.pi*frequency*time)
    bins = np.fft.rfftfreq(len(wave),1/rate)
    peak = bins[np.argmax(abs(np.fft.rfft(wave)))]
    print(peak,"high" if peak>300 else "low")
