import torch
torch.set_num_threads(1)
from torch.utils.data import TensorDataset,DataLoader
x=torch.tensor([[1.],[2.],[3.],[4.]])
y=2*x+1
loader=DataLoader(TensorDataset(x,y),batch_size=2,shuffle=False)
values=[]
for features,targets in loader:
    assert features.shape==targets.shape==(2,1)
    values.append(float(targets.sum()))
print('device',x.device.type,'dtype',str(x.dtype))
labels=['First target batch sum','Second target batch sum']
print([round(float(v),6) for v in values])
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure
fig,ax=plt.subplots(figsize=(8,3),layout="constrained")
ax.bar(range(len(values)),values,color="#42777c")
ax.set_xticks(range(len(labels)),labels,rotation=12)
ax.set_ylabel("Fixture value under stated definition")
ax.set_title('18.2 Read a batch and its device')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.2.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
