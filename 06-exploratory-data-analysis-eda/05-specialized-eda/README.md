<!-- node-id: 6.5; role: topic -->
# Respect order, space and representation
<!-- learning-navigation: start 6.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 9 of 10 in this chapter**
> 📍 Course step 101 of 579 · Current lesson 6.5
>
> **[Next → 6.6 Turn a profile into a reproducible question log](../06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)**
>
> [← Previous · 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-5)

<!-- learning-navigation: end 6.5 top -->

Which parts of a record disappear in an ordinary table summary? Time order, image layout, text sequence, location and graph edges carry information.

Plot the twelve training item counts by submission date. The last large value is a single event and cannot establish seasonality. Count the two-word notes and their word frequencies. A small image grid reveals orientation and channel mistakes before a model sees pixels. A coordinate plot requires a coordinate system, valid bounds and appropriate scales.

![Respect order, space and representation. For time series, inspect missing timestamps, trend and seasonal cycles.](../../assets/figures/06-exploratory-data-analysis-eda/05-specialized-eda/figures/6.5.png)

For time series, inspect missing timestamps, trend and seasonal cycles. Decomposition needs enough cycles and an appropriate period. Autocorrelation compares a series with its lagged copies; partial autocorrelation asks what remains after intervening lags. Temporal dependence changes splitting and uncertainty. For text, tokenization determines word and n-gram counts. For images compare class counts, sample grids, width, height and aspect ratio; duplicates or patient identity can leak across splits. Geospatial density maps depend on projection and sampling coverage, and nearby locations may need spatial holdouts. High-dimensional projections such as PCA, t-SNE and UMAP simplify structure. Fit PCA preprocessing on training data. t-SNE/UMAP neighborhoods depend on parameters and seeds, and two-dimensional clusters alone do not prove distinct populations. This tiny PCA demonstration reports eleven rows by one component after dropping one incomplete row.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/05-specialized-eda/examples/6.5.py`. The [complete script](examples/6.5.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
from collections import Counter
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
print("word frequencies",dict(sorted(Counter(" ".join(data.note).split()).items())))
lengths=data.note.str.split().str.len()
print("note lengths",sorted(lengths.unique().tolist()))
matrix=data[["items","distance_km"]].dropna()
projected=PCA(n_components=1).fit_transform(StandardScaler().fit_transform(matrix))
print("PCA shape",projected.shape)
fig,axes=plt.subplots(1,3,figsize=(10,3),layout="constrained")
axes[0].plot(range(1,13),data["items"],marker="o")
axes[0].set(xlabel="Training day (January 2026)",ylabel="Items",title="Order retained")
axes[1].hist(lengths,bins=[1.5,2.5,3.5],edgecolor="black",color="#42777c")
axes[1].set(xlabel="Words per note",ylabel="Notes",title="Text length")
axes[2].imshow(np.array([[0,1],[1,0]]),vmin=0,vmax=1,cmap="gray")
axes[2].set(xlabel="Column (pixel)",ylabel="Row (pixel)",title="Declared 2 by 2 image")
```

Expected output

```text
word frequencies {'fragile': 4, 'ordinary': 8, 'parcel': 12}
note lengths [2]
PCA shape (11, 1)
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-5"></a>

## Practical quiz

> [!TIP]
> Use notes ['red parcel','red crate','blue crate']. Count words and two-word sequences. Explain why removing order before forming bigrams loses information. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.5.md) · [Fresh retry](practice/6.5.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 9 of 10 in this chapter**
> 📍 Course step 101 of 579 · Current lesson 6.5
>
> **[Next → 6.6 Turn a profile into a reproducible question log](../06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)**
>
> [← Previous · 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-5)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/05-specialized-eda/figures/6.5.png)

<!-- learning-navigation: end 6.5 bottom -->
