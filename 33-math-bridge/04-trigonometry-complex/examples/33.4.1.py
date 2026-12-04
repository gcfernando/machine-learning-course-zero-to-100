import math
amplitude,frequency,phase = 2.,1.,0.
times = [0.,.25,.5,.75,1.]
values = [amplitude*math.sin(2*math.pi*frequency*t+phase) for t in times]
print([round(value,6) for value in values])
print("period seconds",1/frequency)
