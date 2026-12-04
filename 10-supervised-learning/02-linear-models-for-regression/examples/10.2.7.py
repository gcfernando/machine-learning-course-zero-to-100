from statistics import mean
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure

training={"quiet":[0,0,0,8],"busy":[0,4,6,8]}
fitted={}
for group,counts in training.items():
    positive=[value for value in counts if value>0]
    fitted[group]=(len(positive)/len(counts),mean(positive))
predicted={group:probability*size for group,(probability,size) in fitted.items()}
print("positive probability and size",fitted)
print("expected counts",predicted)
assert predicted["quiet"]==2
later=[("quiet",0),("quiet",0),("quiet",8),("busy",4),("busy",0),("busy",8)]
all_training=training["quiet"]+training["busy"]
baseline=mean(all_training)
baseline_mae=mean(abs(y-baseline) for _,y in later)
hurdle_mae=mean(abs(y-predicted[group]) for group,y in later)
zero_share=mean(1-fitted[group][0] for group,_ in later)
positive_mae=mean(abs(y-fitted[group][1]) for group,y in later if y>0)
print("baseline and hurdle MAE",round(baseline_mae,4),round(hurdle_mae,4))
print("predicted zero share and positive-size MAE",zero_share,round(positive_mae,4))
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(predicted.keys(),predicted.values(),color="#42777c")
ax.set(ylabel="Expected events per day",title="Occurrence probability times positive size")
for i,value in enumerate(predicted.values()):ax.text(i,value+.05,str(value),ha="center")
style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/10.2.7.png",dpi=150, bbox_inches="tight", pad_inches=.18)
