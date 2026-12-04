<!-- node-id: 6.4; role: topic -->
# Describe association without claiming its cause
<!-- learning-navigation: start 6.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 8 of 10 in this chapter**
> 📍 Course step 100 of 579 · Current lesson 6.4
>
> **[Next → 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)**
>
> [← Previous · 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-4)

<!-- learning-navigation: end 6.4 top -->

Do more parcels cause later arrival? A scatter plot shows observed co-occurrence. It cannot isolate traffic, distance or dispatch decisions.

Place items on the horizontal axis and route length on the vertical axis. Each mark is one training order with both measurements. The blank distance excludes one row from this plot, so the plotted denominator is eleven. Pearson correlation measures linear association; Spearman compares ranks and can reveal a monotonic pattern. A point-biserial correlation compares a numerical variable and a binary indicator and equals Pearson on the zero/one coding.

![Describe association without claiming its cause. Cramer's V measures association between categories, using a contingency table; sparse tables make inferred significance unstable.](../../assets/figures/06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/figures/6.4.png)

Cramer's V measures association between categories, using a contingency table; sparse tables make inferred significance unstable. Cross-tabulate channel and late to count every combination. Stacked bars can show totals or proportions, so label the denominator. Pair plots repeat scatter plots across numerical pairs. Grouped boxes or violins compare numerical distributions by category; violin widths are estimated densities. Multicollinearity means predictors have redundant linear information. For a predictor's variance inflation factor, fit it from the other predictors and calculate 1/(1-R-squared). Exact redundancy makes the denominator zero. Inspect a duplicated items-times-two feature as an example and remove the duplicate by design. Correlations and VIF describe this training data and depend on chosen predictors.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/examples/6.4.py`. The [complete script](examples/6.4.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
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
```

Expected output

```text
paired rows 11
Pearson 0.729
Spearman 0.991
point biserial 0.496
Cramer V 0.707
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-4"></a>

## Practical quiz

> [!TIP]
> For x=[1,2,3,4] and y=[2,4,6,8], compute both Pearson and Spearman using SciPy. Explain the effect of adding a second predictor equal to 2*x. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.4.md) · [Fresh retry](practice/6.4.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 8 of 10 in this chapter**
> 📍 Course step 100 of 579 · Current lesson 6.4
>
> **[Next → 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)**
>
> [← Previous · 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-4)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/figures/6.4.png)

<!-- learning-navigation: end 6.4 bottom -->
