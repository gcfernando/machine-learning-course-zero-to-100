import numpy as np
interaction=np.array([[1.,1.,np.nan],[1.,np.nan,1.]])
observed=np.isfinite(interaction)
values=[int(observed.sum()),int((~observed).sum())]
labels=['Observed interactions','Unobserved cells']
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
ax.set_ylabel("Fixture value under stated denominator")
ax.set_title('22.1 Distinguish a missing interaction from a rejection')
ax.margins(y=.2)
for i,value in enumerate(values):ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/22.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
