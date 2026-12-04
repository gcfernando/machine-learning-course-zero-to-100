<!-- node-id: 6.2.1; role: section -->
# Choose a plot that matches the kind of value
<!-- learning-navigation: start 6.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 5 of 10 in this chapter**
> 📍 Course step 97 of 579 · Current lesson 6.2.1
>
> **[Next → 6.2.2 Match a data issue to a checked action](02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)**
>
> [← Previous · 6.2 Give each field a meaning before converting it](README.md#give-each-field-a-meaning-before-converting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-2-1)

<!-- learning-navigation: end 6.2.1 top -->

What comparison can the values support? A nominal channel supports counts. A parcel count supports arithmetic. A priority rank supports an order but its steps need not have equal cost.

Count the six web and six phone records. Their two names identify categories. For the twelve item counts, the minimum is one and maximum is twenty. The route distances are measurements in kilometres. Times can represent either absolute timestamps or durations and those roles need different conversions.

![Choose a plot that matches the kind of value. Text consists of symbol sequences, images of spatial pixel arrays, audio of sampled waves and video of time-ordered frames.](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.1.png)

Text consists of symbol sequences, images of spatial pixel arrays, audio of sampled waves and video of time-ordered frames. Geospatial coordinates carry a reference system. Graphs represent nodes and edges. Nested JSON/XML carries structure and keys. These types need contracts for encoding, shape, rate, coordinate system or schema before feature extraction. A numeric class code still denotes a category. Adding codes can create a meaningless calculation.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/02-understanding-data-types/examples/6.2.1.py`. The [complete script](examples/6.2.1.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
print("channel frequencies",data.channel.value_counts().sort_index().to_dict())
print("item range",int(data["items"].min()),int(data["items"].max()))
fig,ax=plt.subplots(figsize=(5,3),layout="constrained")
data.channel.value_counts().sort_index().plot.bar(ax=ax,color="#42777c",rot=0)
ax.set(xlabel="Submission channel",ylabel="Training orders",title="Nominal categories have frequencies")
```

Expected output

```text
channel frequencies {'phone': 6, 'web': 6}
item range 1 20
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-2-1"></a>

## Practical quiz

> [!TIP]
> Four requests use channels ['app','web','app','phone']. Write their frequencies and select a suitable plot. Explain why their average channel is undefined. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.2.1.md) · [Fresh retry](practice/6.2.1.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 6.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 5 of 10 in this chapter**
> 📍 Course step 97 of 579 · Current lesson 6.2.1
>
> **[Next → 6.2.2 Match a data issue to a checked action](02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)**
>
> [← Previous · 6.2 Give each field a meaning before converting it](README.md#give-each-field-a-meaning-before-converting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-2-1)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.1.png)

<!-- learning-navigation: end 6.2.1 bottom -->
