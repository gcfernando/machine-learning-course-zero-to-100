from collections import Counter
import numpy as np
training=['A','B','A','C','B']
popularity=Counter(training)
profile=np.array([1.,0.])
items={'A':np.array([.8,.2]),'B':np.array([.1,.9]),'E':np.array([.6,.4])}
content={name:float(profile@vector/(np.linalg.norm(profile)*np.linalg.norm(vector))) for name,vector in items.items()}
print('training popularity',dict(sorted(popularity.items())))
values=list(content.values())
labels=list(content)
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
ax.set_title('22.2 Compare a popularity score and content similarity')
ax.margins(y=.2)
for i,value in enumerate(values):ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/22.2.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
