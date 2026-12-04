from collections import Counter
training=['A','B','A','C','B']
popularity=Counter(training)
candidates={'U1':['C','E'],'U5':['A','C'],'U2':['B','E']}
relevant={'U1':{'E'},'U5':{'A'},'U2':{'B'}}
ranked={user:sorted(items,key=lambda item:(-popularity[item],item)) for user,items in candidates.items()}
hits={user:int(items[0] in relevant[user]) for user,items in ranked.items()}
print('frozen rankings',ranked)
print('cold-start user U5 hit',hits['U5'],'cold-start item E first',ranked['U1'][0]=='E')
values=[sum(hits.values())/len(hits)]
labels=['Hit@1 across three audited exposure pairs']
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
ax.set_title('22.6.1 Audit an exposure-aware popularity policy')
ax.margins(y=.2)
for i,value in enumerate(values):ax.text(i,value,str(round(float(value),4)),ha="center",va="bottom",fontsize=9)
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/22.6.1.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
