import torch
torch.set_num_threads(1)
from copy import deepcopy
model=torch.nn.Linear(1,1,dtype=torch.float64)
with torch.no_grad():
    model.weight.fill_(2);model.bias.fill_(1)
state=deepcopy(model.state_dict())
restored=torch.nn.Linear(1,1,dtype=torch.float64)
restored.load_state_dict(state)
model.eval();restored.eval()
with torch.no_grad():
    before=model(torch.tensor([[3.]],dtype=torch.float64))
    after=restored(torch.tensor([[3.]],dtype=torch.float64))
assert torch.equal(before,after)
values=[before.item(),after.item()]
labels=['Original prediction','Reloaded prediction']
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
ax.set_title('18.3.6 Prove a saved parameter set reloads correctly')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.3.6.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
