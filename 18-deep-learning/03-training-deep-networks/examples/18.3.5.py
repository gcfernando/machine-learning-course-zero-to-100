import torch
torch.set_num_threads(1)
torch.manual_seed(7)
model=torch.nn.Linear(1,1)
x=torch.tensor([[-1.],[0.],[1.]])
y=2*x+1
optimizer=torch.optim.SGD(model.parameters(),lr=.1)
values=[]
for epoch in range(60):
    optimizer.zero_grad()
    prediction=model(x)
    assert prediction.shape==y.shape
    loss=((prediction-y)**2).mean()
    if epoch in [0,59]:values.append(loss.item())
    loss.backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    optimizer.step()
labels=['Tiny-batch initial MSE','Tiny-batch final MSE']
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
ax.set_title('18.3.5 Check a tiny batch before scaling up')
ax.margins(y=.2)
for i,value in enumerate(values):
    ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/18.3.5.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
