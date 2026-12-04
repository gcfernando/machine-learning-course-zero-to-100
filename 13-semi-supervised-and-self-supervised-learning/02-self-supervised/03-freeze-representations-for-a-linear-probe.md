<!-- node-id: 13.2.3; role: section -->
# Freeze representations for a linear probe
<!-- learning-navigation: start 13.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 10 of 14 in this chapter**
> 📍 Course step 251 of 579 · Current lesson 13.2.3
>
> **[Next → 13.3 Decide which scarce labels to acquire](../03-related-settings/README.md#decide-which-scarce-labels-to-acquire)**
>
> [← Previous · 13.2.2 Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2-3)

<!-- learning-navigation: end 13.2.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does a downstream classifier learn? A linear probe freezes a representation and fits only a simple linear head using labeled training data. Fine-tuning updates the representation too. Transfer learning reuses learned information for a new task. Compare these methods with the same label budget, fixed splits and declared training resources.

A linear probe can reveal that a target is recoverable from a representation, but it does not prove a feature is causal or robust outside the evaluation population. The tiny regressor uses a fixed two-dimensional embedding. Only its output coefficients fit. Keep feature scaling inside the allowed training partition if it is learned.

![Frozen embedding coordinates. Labeled training outputs0,1,1,2. Linear head coefficients[1,1]. New[2,1] ->3.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.3.py`.

```python
from sklearn.linear_model import LinearRegression
features = [[0.,0.],[1.,0.],[0.,1.],[1.,1.]]
y = [0.,1.,1.,2.]
head = LinearRegression().fit(features,y)
print(head.coef_.round(6).tolist())
print(round(float(head.predict([[2.,1.]])[0]),6))
```

Expected output

```text
[1.0, 1.0]
3.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-2-3"></a>

## Practical quiz

> [!TIP]
> Use embedding[1,2] with the same frozen head. Predict the output and explain which model part stayed fixed. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.3.md) · [Fresh retry](practice/13.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 10 of 14 in this chapter**
> 📍 Course step 251 of 579 · Current lesson 13.2.3
>
> **[Next → 13.3 Decide which scarce labels to acquire](../03-related-settings/README.md#decide-which-scarce-labels-to-acquire)**
>
> [← Previous · 13.2.2 Compare representation similarities](02-compare-representation-similarities.md#compare-representation-similarities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.3.png)

<!-- learning-navigation: end 13.2.3 bottom -->
