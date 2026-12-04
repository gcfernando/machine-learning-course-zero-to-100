<!-- node-id: 10.2.7; role: section -->
# Combine occurrence and positive count size
<!-- learning-navigation: start 10.2.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 10 of 23 in this chapter**
> 📍 Course step 193 of 579 · Current lesson 10.2.7
>
> **[Next → 10.3 Predict an event before choosing an action](../03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action)**
>
> [← Previous · 10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-10-2-7)

<!-- learning-navigation: end 10.2.7 top -->

How does this method turn known inputs into a checked prediction? Complete the [chapter prediction contract](../README.md) before running it.

If a count is positive on one of four days and has average size eight on those days, its expected value is one quarter times eight, or two. A hurdle model separates the chance of any occurrence from the strictly positive count distribution. A zero-inflated model can also produce zeros from its count component. The accompanying reference activity compares a pooled empirical count baseline with a two-part conditional empirical model on the same held-out counts.

![Quiet days have expected count 2; busy days have expected count 4.5. The zero probability and positive size are fitted on training days.](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.7.png)

Read the expected-count axis as events per day. A count expectation may be fractional. Individual positive-count draws still use the empirical distribution of strictly positive training counts.

## Run and inspect

Each day type has four training counts. Fit its event frequency and positive-count empirical distribution before opening the six later counts. The pooled baseline uses all eight training days. Both candidates are compared on the same six later days; no later count changes either fit.

From the course folder run `python 10-supervised-learning/02-linear-models-for-regression/examples/10.2.7.py`. The [complete file](examples/10.2.7.py) also draws the local figure. Its numerical calculation is

```python
from statistics import mean
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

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

```

Expected output

```text
positive probability and size {'quiet': (0.25, 8), 'busy': (0.75, 6)}
expected counts {'quiet': 2.0, 'busy': 4.5}
baseline and hurdle MAE 3.3333 3.0833
predicted zero share and positive-size MAE 0.5 1.3333
```

The bracketed values are daily event counts. Each fitted pair contains probability of a positive day and mean positive size. Their product is the expected daily count. The positive-size error uses only later days with nonzero counts. The all-count error uses all six later days. Predicted zero share is averaged over those six day types.

<a id="quiz-10-2-7"></a>

## Practical quiz

> [!TIP]
> A new type of day has a positive-count probability of 0.4 and mean positive size five. Calculate its expected count and compare it with another type having probability 0.2 and positive mean size ten. Explain what differs despite equal means.

<details><summary><strong>Optional hint</strong></summary>

Multiply probability by positive mean size, then inspect the chance of zero.
</details>

[Worked answer](solutions/10.2.7.md) · [Fresh retry](practice/10.2.7.md)

You are ready when your prediction matches the frozen model's output and your explanation preserves the split. If you got stuck, inspect the fit/predict boundary and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Compare the related methods on the same permitted data](../advanced-guide.md)
<!-- learning-navigation: start 10.2.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 10 of 23 in this chapter**
> 📍 Course step 193 of 579 · Current lesson 10.2.7
>
> **[Next → 10.3 Predict an event before choosing an action](../03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action)**
>
> [← Previous · 10.2.6 Return a transformed target to currency units](06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-10-2-7)
> 🔎 [Open full-size figure](../../assets/figures/10-supervised-learning/02-linear-models-for-regression/figures/10.2.7.png)

<!-- learning-navigation: end 10.2.7 bottom -->
