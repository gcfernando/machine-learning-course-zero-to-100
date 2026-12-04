<!-- node-id: 6.2; role: topic -->
# Give each field a meaning before converting it
<!-- learning-navigation: start 6.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 4 of 10 in this chapter**
> 📍 Course step 96 of 579 · Current lesson 6.2
>
> **[Next → 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)**
>
> [← Previous · 6.1.1 Profile a permitted fitting cohort](../01-goals-of-eda/01-profile-development-data.md#profile-a-permitted-fitting-cohort)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-2)

<!-- learning-navigation: end 6.2 top -->

Does an integer column always measure a quantity? The text identifier T01 names an order. Its digits do not express how large the order is.

Read a row as one submitted order. items counts parcels, distance_km measures route length, channel names the submission route and late records a later binary outcome. A timestamp locates an event in time. Keep the prediction-time fields separate from the outcome and its availability date.

![Give each field a meaning before converting it. The values stored by a library and the statistical meaning are separate decisions.](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.png)

The values stored by a library and the statistical meaning are separate decisions. A postal code can be text even when it uses only digits. An ordered category has a meaningful order, while a nominal category has names without a natural ranking. Preserve units and category definitions in the data contract.

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/02-understanding-data-types/examples/6.2.py`. The [complete script](examples/6.2.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
roles={"items":"discrete count","distance_km":"continuous measurement","channel":"nominal category","late":"binary outcome"}
print(roles)
print("rows",len(data),"unique order IDs",data.order_id.nunique())
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.axis("off")
for i,(field,role) in enumerate(roles.items()):ax.text(.02,.85-i*.22,field+"  ->  "+role,fontsize=12)
ax.set_title("One row is one submitted order")
```

Expected output

```text
{'items': 'discrete count', 'distance_km': 'continuous measurement', 'channel': 'nominal category', 'late': 'binary outcome'}
rows 12 unique order IDs 12
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<a id="quiz-6-2"></a>

## Practical quiz

> [!TIP]
> A supplier has product_code='0012', count=12 and priority='high'. Name a suitable meaning and representation for each before loading it. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.2.md) · [Fresh retry](practice/6.2.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [01-statistical-data-types](01-statistical-data-types.md)
- [02-issues-and-preprocessing](02-issues-and-preprocessing.md)
<!-- learning-navigation: start 6.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 4 of 10 in this chapter**
> 📍 Course step 96 of 579 · Current lesson 6.2
>
> **[Next → 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)**
>
> [← Previous · 6.1.1 Profile a permitted fitting cohort](../01-goals-of-eda/01-profile-development-data.md#profile-a-permitted-fitting-cohort)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-2)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.png)

<!-- learning-navigation: end 6.2 bottom -->
