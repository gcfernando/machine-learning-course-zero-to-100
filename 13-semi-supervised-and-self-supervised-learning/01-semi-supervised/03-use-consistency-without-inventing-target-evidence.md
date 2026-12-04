<!-- node-id: 13.1.3; role: section -->
# Use consistency without inventing target evidence
<!-- learning-navigation: start 13.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 5 of 14 in this chapter**
> 📍 Course step 246 of 579 · Current lesson 13.1.3
>
> **[Next → 13.1.4 Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)**
>
> [← Previous · 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-3)

<!-- learning-navigation: end 13.1.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Should two valid views of one input agree? Consistency regularization penalizes disagreement between predictions after label-preserving perturbations. A Pi-model compares noisy passes; Mean Teacher averages model weights to construct a smoother target. MixMatch blends sharpening, guessed labels and mixed inputs. FixMatch uses confident predictions from weak augmentation as targets for stronger augmentation.

The tiny calculation measures a squared probability difference and applies a confidence gate. It illustrates the loss contract, without training a full image model. A rotation may change a digit's class, so augmentation must be justified for the task. Unlabeled out-of-domain examples and confidently wrong targets can damage results. Compare fixed labeled-only and semi-supervised training under equal budgets.

![Weak view probability.95. Strong view probability.8. Squared difference.0225. Gate weak confidence >=.9.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.3.py`.

```python
weak_probability = .95
strong_probability = .8
threshold = .9
consistency = (weak_probability-strong_probability)**2
print(round(consistency,6), weak_probability>=threshold)
teacher = .9*.7 + .1*.9
print(round(teacher,6))
```

Expected output

```text
0.0225 True
0.72
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-1-3"></a>

## Practical quiz

> [!TIP]
> Set strong probability to .9. Compute the consistency penalty and explain the confidence gate. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.3.md) · [Fresh retry](practice/13.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 5 of 14 in this chapter**
> 📍 Course step 246 of 579 · Current lesson 13.1.3
>
> **[Next → 13.1.4 Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)**
>
> [← Previous · 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.3.png)

<!-- learning-navigation: end 13.1.3 bottom -->
