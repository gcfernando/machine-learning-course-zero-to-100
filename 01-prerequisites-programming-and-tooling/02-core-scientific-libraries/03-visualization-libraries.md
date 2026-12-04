<!-- node-id: 1.2.3; role: section -->
# Save a labeled parcel plot
<!-- learning-navigation: start 1.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 9 of 17 in this chapter**
> 📍 Course step 17 of 579 · Current lesson 1.2.3
>
> **[Next → 1.2.4 Choose a library around a checked interface](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)**
>
> [← Previous · 1.2.2 Filter a DataFrame and preserve row identity](02-pandas-and-polars.md#select-rows-from-a-named-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-3)

<!-- learning-navigation: end 1.2.3 top -->

[Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

How can another person read the two van counts? You need the earlier table and the graph-reading bridge in §33.2.1. Matplotlib places a chart inside a Figure. An Axes is the plotting area that holds the bars, labels and scale.

Van A has two parcels and van B has five. On paper draw a baseline at zero and count up two steps for A, then five steps for B. Label the vertical scale Parcels. Without this unit, a reader would have to guess whether the heights measured parcels or minutes.

![Horizontal bars show Van A with 2 parcels and Van B with 5, both measured from zero.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-3.png)

Read the van names from top to bottom and compare the bar lengths. The plot below shows the same two counts with vertical bars, as saved by the Python example.

![Van A carried two parcels and van B five. The vertical scale starts at zero and measures parcels.](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/van-parcels.png)

Look at the vertical unit before comparing heights. The B bar rises three parcels above A. The executable example below generates this chart from the same two counts.

## Run and inspect

Use the course folder as your working directory. Save or open [examples/1-2-3.py](examples/1-2-3.py). Run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1-2-3.py`.

```python
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
output = Path("outputs")
output.mkdir(exist_ok=True)
figure, axes = plt.subplots(figsize=(5, 3.6), layout="constrained")
bars = axes.bar(["A", "B"], [2, 5], width=0.56, color=["#146897", "#087864"])
axes.bar_label(bars, padding=4, fontsize=14, fontweight="bold")
axes.spines[["top", "right"]].set_visible(False)
axes.set_axisbelow(True)
axes.grid(axis="y", color="#dce4ec")
axes.set_title("Parcels carried by each van", loc="left", fontweight="bold")
axes.set_xlabel("Van")
axes.set_ylabel("Parcels")
axes.set_ylim(0, 6)
figure.savefig(output / "van-parcels.png", dpi=150, bbox_inches="tight")
plt.close(figure)
print("A 2 parcels")
print("B 5 parcels")
print("outputs/van-parcels.png")
```

The expected terminal output is

```text
A 2 parcels
B 5 parcels
outputs/van-parcels.png
```

Path names a folder. mkdir creates it if needed. Agg selects a file-rendering backend so the command works without a window. subplots returns the whole figure and its plotting area. bar pairs each name with its count. The two set-label calls name the axes, and set_ylim includes zero. savefig writes a PNG. close releases the plotting resources. Open the saved file and compare both heights with the printed counts. Change B to 4, rerun and check that the bar changes. A permission error means the output folder could not be written. Work in a writable extracted course folder. The extension below compares Seaborn and Plotly views of the same observations.

## Make static and interactive views of the same observations

Matplotlib separates a Figure, the whole canvas, from Axes, the plotting region. Seaborn maps table columns onto marks and supplies statistical plotting conventions. This example uses one measured row per van and disables aggregation uncertainty marks. Plotly writes an interactive HTML chart. Open outputs/chapter-one/plotly-counts.html in a browser to inspect the marks. Its JavaScript is embedded so the saved plot works offline. Every bar starts at zero parcels, so its length can represent the count. The observed counts are 2,4,3. There is no uncertainty interval because repeated measurements or a sampling model have yet to be supplied.

Save or open [plot_extensions.py](examples/plot_extensions.py) and run `python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/plot_extensions.py` from the course folder.

```python
from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.express as px

out = Path(__file__).resolve().parents[3] / "outputs" / "chapter-one"
out.mkdir(parents=True, exist_ok=True)
data = pd.DataFrame({"van": ["A", "B", "C"], "parcels": [2, 4, 3]})
fig, ax = plt.subplots(figsize=(5, 3.6), layout="constrained")
sns.barplot(data=data, x="van", y="parcels", errorbar=None, ax=ax, color="#126c91", saturation=1)
ax.bar_label(ax.containers[0], padding=3, fontsize=13, fontweight="bold")
ax.margins(y=0.18)
ax.set_axisbelow(True)
ax.grid(axis="y", color="#dce4ec")
sns.despine(ax=ax)
ax.set(xlabel="Van", ylabel="Parcels", title="Parcels carried by each van")
fig.savefig(out / "seaborn-counts.png", dpi=180)
interactive = px.bar(data, x="van", y="parcels", labels={"parcels": "Parcels"}, title="Parcels carried by each van", text="parcels", color_discrete_sequence=["#126c91"])
interactive.write_html(out / "plotly-counts.html", include_plotlyjs=True)
print(data["parcels"].tolist())
print("PNG and offline HTML saved")
```

**Guided change.** Change B to six parcels, predict which bar will be tallest, and regenerate both files. [Check your answer](solutions/plot_extensions.md).

<a id="quiz-1-2-3"></a>

## Practical quiz

> [!TIP]
> Plot C with three parcels and D with four. Keep zero on the vertical scale and label the unit. Save as a different filename and explain which bar is taller.

Attempt it before opening the answer. Produce the requested values and explain their meaning.

<details><summary><strong>Optional hint</strong></summary>

Change both names and values together.

</details>

[Worked answer](solutions/1-2-3.md) · [Fresh retry](practice/1-2-3.md)

You are ready when your values agree with the answer and you can explain each unit or status. If a step needed help, revisit this worked example and try the fresh retry before opening its answer.

[Sources and verified scope](../../docs/chapter-one-tools-sources.md)


[Chapter completion sources](../completion-sources.md)
<!-- learning-navigation: start 1.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 9 of 17 in this chapter**
> 📍 Course step 17 of 579 · Current lesson 1.2.3
>
> **[Next → 1.2.4 Choose a library around a checked interface](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface)**
>
> [← Previous · 1.2.2 Filter a DataFrame and preserve row identity](02-pandas-and-polars.md#select-rows-from-a-named-table)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-3)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1-2-3.png)

<!-- learning-navigation: end 1.2.3 bottom -->
