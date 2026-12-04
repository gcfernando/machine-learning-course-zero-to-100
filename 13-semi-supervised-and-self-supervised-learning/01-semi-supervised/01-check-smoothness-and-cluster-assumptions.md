<!-- node-id: 13.1.1; role: section -->
# Check smoothness and cluster assumptions
<!-- learning-navigation: start 13.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 3 of 14 in this chapter**
> 📍 Course step 244 of 579 · Current lesson 13.1.1
>
> **[Next → 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)**
>
> [← Previous · 13.1 Learn with a small labeled subset](README.md#learn-with-a-small-labeled-subset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-1)

<!-- learning-navigation: end 13.1.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Do nearby points share labels? The smoothness assumption says small changes in the representation usually preserve a label. The cluster assumption favors a boundary through sparse regions. A manifold assumption says high-dimensional observations concentrate near a lower-dimensional structure along which labels vary smoothly. These are assumptions about representation and task, not universal facts.

Imagine two positions .1 and .2 that are close numerically but have opposite labels because a threshold lies between them. Propagating labels across that boundary can fail. Plot labeled examples, inspect known exceptions and use a representative labeled development set to assess the assumption before introducing generated labels.

![Sorted points0,.1,9.9,10. Neighbor gaps.1,9.8,.1. Largest gap9.8. Verify geometry against labels.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.1.py`.

```python
points = [0., .1, 9.9, 10.]
gaps = [right-left for left,right in zip(points,points[1:])]
print([round(g,6) for g in gaps])
print("largest gap index", max(range(len(gaps)),key=gaps.__getitem__))
```

Expected output

```text
[0.1, 9.8, 0.1]
largest gap index 1
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-1-1"></a>

## Practical quiz

> [!TIP]
> Use points [0,.2,.3,10]. Identify the largest gap and explain why density alone cannot prove its label boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.1.md) · [Fresh retry](practice/13.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 3 of 14 in this chapter**
> 📍 Course step 244 of 579 · Current lesson 13.1.1
>
> **[Next → 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)**
>
> [← Previous · 13.1 Learn with a small labeled subset](README.md#learn-with-a-small-labeled-subset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.1.png)

<!-- learning-navigation: end 13.1.1 bottom -->
