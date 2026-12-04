import torch
torch.set_num_threads(1)
weight=torch.tensor(2.,dtype=torch.float64,requires_grad=True)
loss=(3*weight-5)**2
loss.backward()
eps=1e-5
objective=lambda w:(3*w-5)**2
numeric=(objective(2+eps)-objective(2-eps))/(2*eps)
assert abs(weight.grad.item()-6)<1e-12 and abs(numeric-6)<1e-8
updated=weight.detach()-.1*weight.grad
values=[loss.item(),objective(updated.item())]
labels=['Before update loss','After update loss']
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
ax.set_title('18.1.5 Check one update three ways')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.1.5.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
