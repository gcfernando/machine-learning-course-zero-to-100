<!-- node-id: 1.2.3; role: section -->
# Save a labeled parcel plot

**By the end of this unit, you can read two outcomes from a labeled plot and explain the limits of a two-point comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.2 Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) → 1.2.3 Visualization Libraries

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.2.3 · Visualization Libraries.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

**Build on the parent lesson.** [1.2 · Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) introduces how to choose a Python library for reading a table, calculating a number or drawing a figure.

**Before you start.** A table organizes observations in rows and fields in columns. An array holds values in numbered positions. [Revisit 1.1 · Python for Machine Learning](../01-python-for-machine-learning/README.md#python-for-machine-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Save a labeled parcel plot](#lesson-1-2-3-part-1) · [2. Work it out · Read two outcomes from a labeled plot and explain the limits of a two-point comparison](#lesson-1-2-3-part-2) · [3. From the saved model to the browser](#lesson-1-2-3-part-3) · [Practice and answers](#lesson-1-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-1-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 1.2.3 / Steps 1–3 · Save a labeled parcel plot</strong></p>

<a id="lesson-1-2-3-step-1"></a>

## 1. Introduction: build intuition

Two observations sit over the same x-coordinate. If one dot hides the other, your plot can turn two real calls into one apparent observation. You’ll choose marks that keep both visible.

<a id="lesson-1-2-3-step-2"></a>

## 2. What it is and why it matters

An axis gives a position meaning. Here horizontal distance measures prior contacts and the two vertical levels identify calls. Marker shapes, text and labels convey the observed outcome even if colors are hard to distinguish.

<a id="lesson-1-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use labels to select named fields and positions for numerical operations. Check the names and order when moving from one representation to the other.

Use a labeled plot for comparing observations at a glance and a table to report precise values. For just two observations avoid a smoothed curve: it would suggest a trend the data cannot support.

<a id="lesson-1-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 1.2.3 / Steps 4–5 · Work it out · Read two outcomes from a labeled plot and explain the limits of a two-point comparison</strong></p>

<a id="lesson-1-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Both emails have count 1. Their eventual outcomes are 0 and 1. Two marks at the same x-position can share the scale while occupying separately labeled event rows. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

![Two different email calls are labeled at one prior contact, one with each outcome.](../../assets/figures/pre-call/two-calls.png)

Read the count at the horizontal position and the outcome beside each mark. [Complete Matplotlib and Seaborn figure code](../../projects/pre-call/lesson_figures.py)

<a id="lesson-1-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two email calls with one earlier contact have outcomes 0 and 1. Use this case to read two outcomes from a labeled plot and explain the limits of a two-point comparison.

**Worked reasoning.** Would a line joining them establish a trend? You have two observations at the same input, showing different outcomes.

In `outcome_chart` each event receives its own horizontal line. Place both marks at x = 1, write the event ID at the left margin, and label the observed result beside each mark. The programming example prints the two source pairs (1, 0) and (1, 1).

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.2.3**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    print("1.2.3 points (prior count, outcome):",
          [(int(r["prior_contacts"]), int(r["subscribed_within_7d"])) for r in rows if r["channel"] == "email"])

### Miniature worked example and further practice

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

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 1.2.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>A 2 parcels</code> |
| Terminal · final line | <code>outputs/van-parcels.png</code> |

</details>

<a id="lesson-1-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 1.2.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-1-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

Use this plot to explain why identical features need not guarantee identical outcomes. Changing how the points are drawn leaves the fitted preprocessing and score intact. A model comparison still needs held-out predictions and a declared metric. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The chart in the lesson displays historical outcomes. The form’s 33.0% for 1/email is an estimate. Labeling it this way keeps the user from interpreting the result as an observed subscription. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** In `outcome_chart` each event receives its own horizontal line.

**Check your understanding.** Which visual choice lets someone distinguish the observations without relying on color?

**Try it.** Read both outcomes from the rendered plot and explain why drawing a trend line would be misleading.

[Check the shared-project answers](../shared-project-answers.md#answer-1-2-3)

<a id="quiz-1-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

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

**You’re ready to continue when you can read two outcomes from a labeled plot and explain the limits of a two-point comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [1.2.4 · Machine Learning Libraries](04-machine-learning-libraries.md#choose-a-library-around-a-checked-interface). There you will identify the preprocessing values a fitted model needs for a new call.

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
