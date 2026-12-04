import torch
torch.set_num_threads(1)
q=torch.eye(2);k=torch.eye(2);v=torch.tensor([[2.,0.],[0.,4.]])
scores=q@k.T/(2**.5)
scores=scores.masked_fill(torch.triu(torch.ones(2,2,dtype=torch.bool),diagonal=1),float('-inf'))
weights=torch.softmax(scores,dim=-1)
output=weights@v
assert torch.allclose(weights.sum(-1),torch.ones(2))
print('attention output',output.tolist())
values=weights.flatten().tolist()
labels=['Query1/key1','Query1/key2 masked','Query2/key1','Query2/key2']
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
ax.set_title('18.5.2 Mask future positions before attention')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.5.2.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
