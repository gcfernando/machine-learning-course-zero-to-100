"""Original synthetic audio representation and grouped classification lab."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.signal import stft,resample_poly
from scipy.fft import dct
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
CH=Path(__file__).resolve().parents[1]
rate=2000;t=np.arange(rate)/rate;wave=np.sin(2*np.pi*200*t)
f,times,Z=stft(wave,fs=rate,nperseg=200,noverlap=100,boundary=None,padded=False)
power=abs(Z)**2
hz_to_mel=lambda hz:2595*np.log10(1+hz/700)
mel_to_hz=lambda mel:700*(10**(mel/2595)-1)
edges=mel_to_hz(np.linspace(hz_to_mel(0),hz_to_mel(rate/2),10))
filters=[]
for left,center,right in zip(edges[:-2],edges[1:-1],edges[2:]):
    filters.append(np.maximum(0,np.minimum((f-left)/(center-left),(right-f)/(right-center))))
mel=np.array(filters)@power;logmel=np.log(np.maximum(mel,1e-12));mfcc=dct(logmel,type=2,axis=0,norm='ortho')[:4]
fig, axes = plt.subplots(2, 2, figsize=(10.6, 6.8), layout="constrained")
axes[0, 0].plot(t[:100], wave[:100], color="#126a91", linewidth=2)
axes[0, 0].set(xlabel="Time (seconds)", ylabel="Amplitude", title="200 Hz tone · first 0.05 seconds")
axes[0, 0].grid(axis="y", color="#d7e2eb")
axes[0, 0].spines[["top", "right"]].set_visible(False)
panels = [
    (axes[0, 1], np.log10(np.maximum(power, 1e-12)), "Power spectrogram", "Frequency (Hz)", "log₁₀ power", "viridis"),
    (axes[1, 0], logmel, "Mel-band energies", "Mel-band index", "Natural log energy", "magma"),
    (axes[1, 1], mfcc, "First four MFCCs", "Coefficient index", "Coefficient value", "cividis"),
]
for ax, data, title, label, units, palette in panels:
    # Each column represents one frame centered at times[j]; center each row on its bin.
    half_frame = (times[1] - times[0]) / 2
    bin_width = f[1] - f[0] if data.shape[0] == len(f) else 1
    extent = [times[0] - half_frame, times[-1] + half_frame, -bin_width / 2,
              (data.shape[0] - 0.5) * bin_width]
    plot = ax.imshow(data, aspect="auto", origin="lower", extent=extent,
                     interpolation="nearest", cmap=palette)
    ax.set(xlabel="Frame-center time (seconds)", ylabel=label, title=title)
    if data.shape[0] < 10:
        ax.set_yticks(range(data.shape[0]))
    fig.colorbar(plot, ax=ax, label=units, pad=.025)
for ax in axes.flat:
    ax.title.set_fontweight("bold")
fig.savefig(CH/"evidence/audio-representations.png", dpi=165)
plt.close(fig)
# Six independent synthetic recording groups,each with both classes.
rng=np.random.default_rng(7);X=[];y=[];groups=[]
def feature(wave,rate):
    frequencies=np.fft.rfftfreq(len(wave),1/rate)
    return [float(frequencies[np.argmax(abs(np.fft.rfft(wave)))])]
for group in range(6):
    for label,frequency in enumerate([200,400]):
        phase=.2*group
        audio=np.sin(2*np.pi*(frequency+group)*t+phase)
        X.append(feature(audio,rate));y.append(label);groups.append(group)
train=[i for i,g in enumerate(groups) if g<4];final=[i for i,g in enumerate(groups) if g>=4]
assert {groups[i] for i in train}.isdisjoint(groups[i] for i in final)
model=make_pipeline(StandardScaler(),LogisticRegression(C=1,random_state=7)).fit(np.array(X)[train],np.array(y)[train])
pred=model.predict(np.array(X)[final]);clean_correct=int(sum(pred==np.array(y)[final]))
noisy=[]
for i in final:
    frequency=[200,400][y[i]]+groups[i]
    audio=np.sin(2*np.pi*frequency*t+.2*groups[i])+rng.normal(0,.5,len(t))
    noisy.append(feature(audio,rate))
noisy_pred=model.predict(noisy)
# Proper polyphase resampling keeps duration and tone frequency.
resampled=resample_poly(wave,1,2)
assert len(resampled)==1000 and abs(feature(resampled,1000)[0]-200)<1e-10
assert power.shape==(101,19) and mel.shape==(8,19) and mfcc.shape==(4,19)
report=dict(environment=sys.version,seed=7,source='original synthetic tones-v1',sample_rate=rate,seconds=1,representations=dict(stft=list(power.shape),log_mel=list(logmel.shape),mfcc=list(mfcc.shape)),split=dict(train_groups=[0,1,2,3],final_groups=[4,5],train_rows=len(train),final_rows=len(final)),clean=dict(correct=clean_correct,total=len(final),predictions=pred.tolist()),noisy=dict(std=.5,correct=int(sum(noisy_pred==np.array(y)[final])),total=len(final),predictions=noisy_pred.tolist()),resampled=dict(rate=1000,samples=len(resampled),peak=feature(resampled,1000)[0]))
(CH/'evidence/audio-lab-report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
