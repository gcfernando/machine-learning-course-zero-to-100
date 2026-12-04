import torch
torch.set_num_threads(1)
torch.manual_seed(7)
layer=torch.nn.Dropout(p=.5)
x=torch.ones(1000)
layer.train()
training=layer(x)
layer.eval()
evaluation=layer(x)
values=[training.mean().item(),evaluation.mean().item()]
labels=['Observed training mean','Evaluation mean']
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
ax.set_title('18.3.3 Distinguish dropout training and evaluation')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.3.3.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
