from math import log2
relevance=[0,1,1]
k=2
precision=sum(relevance[:k])/k
recall=sum(relevance[:k])/sum(relevance)
rr=1/(relevance.index(1)+1)
dcg=sum(r/log2(i+2) for i,r in enumerate(relevance[:k]))
ideal=sum(r/log2(i+2) for i,r in enumerate(sorted(relevance,reverse=True)[:k]))
values=[precision,recall,rr,dcg/ideal]
labels=['Precision@2','Recall@2','Reciprocal rank','NDCG@2']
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
ax.set_title('22.6 Read a ranking metric with its denominator')
ax.margins(y=.2)
for i,value in enumerate(values):ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/22.6.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
