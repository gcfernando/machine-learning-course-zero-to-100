from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visual_theme import style_figure
data=training()
from scipy.stats import pearsonr,spearmanr,pointbiserialr,chi2_contingency
import numpy as np
paired=data[["items","distance_km","late"]].dropna()
print("paired rows",len(paired))
print("Pearson",round(pearsonr(paired["items"],paired.distance_km).statistic,3))
print("Spearman",round(spearmanr(paired["items"],paired.distance_km).statistic,3))
print("point biserial",round(pointbiserialr(paired.late,paired["items"]).statistic,3))
table=__import__("pandas").crosstab(data.channel,data.late)
chi2=chi2_contingency(table,correction=False).statistic
v=np.sqrt(chi2/(table.to_numpy().sum()*min(table.shape[0]-1,table.shape[1]-1)))
print("Cramer V",round(v,3))
fig,axes=plt.subplots(1,2,figsize=(8,3),layout="constrained")
axes[0].scatter(paired["items"],paired.distance_km,marker="x",color="#18363c")
axes[0].set(xlabel="Items",ylabel="Distance (km)",title="Eleven complete pairs")
corr=paired.corr()
image=axes[1].imshow(corr,vmin=-1,vmax=1,cmap="coolwarm")
for row in range(3):
    for col in range(3):
        axes[1].text(col,row,f"{corr.iloc[row,col]:.2f}",ha="center",va="center",color="black")
axes[1].set(xticks=range(3),yticks=range(3),xticklabels=corr.columns,yticklabels=corr.columns,title="Pearson correlations")
fig.colorbar(image,ax=axes[1],label="Correlation")

style_figure(fig)
fig.savefig(Path(__file__).resolve().parents[1]/"figures/6.4.png",dpi=150, bbox_inches="tight", pad_inches=.18)
plt.close(fig)
