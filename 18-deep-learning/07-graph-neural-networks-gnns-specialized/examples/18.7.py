import torch
torch.set_num_threads(1)
adjacency=torch.tensor([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])
features=torch.tensor([[1.],[2.],[4.]])
with_self=adjacency+torch.eye(3)
aggregation=with_self/with_self.sum(1,keepdim=True)
updated=aggregation@features
values=updated.flatten().tolist()
labels=['Node A','Node B','Node C']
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
ax.set_title('18.7 Aggregate a declared neighborhood')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.7.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
