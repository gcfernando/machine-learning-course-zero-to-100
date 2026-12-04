<!-- node-id: 13.1; role: topic -->
# Learn with a small labeled subset
<!-- learning-navigation: start 13.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 2 of 14 in this chapter**
> 📍 Course step 243 of 579 · Current lesson 13.1
>
> **[Next → 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)**
>
> [← Previous · 13 Learn with scarce labels and reusable representations](../README.md#learn-with-scarce-labels-and-reusable-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1)

<!-- learning-navigation: end 13.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can unlabeled observations help identify a boundary? Four one-dimensional points lie near zero or near ten. Only the endpoints have labels. Label propagation links nearby inputs and uses the labeled endpoints to infer the unlabeled middle points. It relies on geometry matching label structure. More unlabeled records can make a wrong geometry assumption more influential.

Keep final test inputs outside graph fitting for an inductive claim. If a method uses the evaluation inputs during fitting without their labels, it is transductive and needs that deployment setting stated. Compare a labeled-only baseline on a separate untouched set and track the source of every human and generated label.

![Inputs0,.1,9.9,10. Endpoint labels0 and1. Nearby graph relations. Inferred labels0,0,1,1.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.py`.

```python
from sklearn.semi_supervised import LabelSpreading
X = [[0.],[.1],[9.9],[10.]]
y = [0,-1,-1,1]
model = LabelSpreading(kernel="rbf", gamma=1).fit(X,y)
print(model.transduction_.tolist())
print(model.predict([[.2],[9.8]]).tolist())
```

Expected output

```text
[0, 0, 1, 1]
[0, 1]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-1"></a>

## Practical quiz

> [!TIP]
> Change the evaluation inputs to [.3,9.7]. Predict the labels and explain why these are separate from graph fitting. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.md) · [Fresh retry](practice/13.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md)
- [13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md)
- [13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md)
- [13.1.4 Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md)
<!-- learning-navigation: start 13.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 2 of 14 in this chapter**
> 📍 Course step 243 of 579 · Current lesson 13.1
>
> **[Next → 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)**
>
> [← Previous · 13 Learn with scarce labels and reusable representations](../README.md#learn-with-scarce-labels-and-reusable-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.png)

<!-- learning-navigation: end 13.1 bottom -->
