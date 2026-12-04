import torch
torch.set_num_threads(1)
backbone=torch.nn.Linear(1,1)
with torch.no_grad():backbone.weight.fill_(2);backbone.bias.zero_()
backbone.requires_grad_(False)
x=torch.tensor([[3.]])
feature=backbone(x)
assert not any(p.requires_grad for p in backbone.parameters())
values=[feature.item()]
labels=['Frozen feature for input three']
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
ax.set_title('18.8 Freeze a feature extractor deliberately')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.8.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
