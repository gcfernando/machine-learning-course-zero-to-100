<!-- node-id: 13.2; role: topic -->
# Create supervision from the input itself
<!-- learning-navigation: start 13.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 7 of 14 in this chapter**
> 📍 Course step 248 of 579 · Current lesson 13.2
>
> **[Next → 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)**
>
> [← Previous · 13.1.4 Audit continuous pseudo-labels in regression](../01-semi-supervised/04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2)

<!-- learning-navigation: end 13.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Where does the target come from without human labels? A sequence such as pack,ship,deliver yields pack as input and ship as next-token target, then ship and deliver. The data supplies the supervisory relation. A useful pretext task can teach representations that transfer to a labeled task. It need not match that downstream goal perfectly.

Use only permitted pretraining data. Near-duplicate documents or future records in pretraining can contaminate a downstream test. Split at the original unit before generating windows or augmentations, so related views do not cross evaluation boundaries. Track source and time even though no human target was purchased.

![Raw sequence pack,ship,deliver. Shift target one position. Pairs(pack,ship),(ship,deliver). Input generates supervision.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.py`.

```python
tokens = ["pack","ship","deliver"]
pairs = list(zip(tokens[:-1], tokens[1:]))
print(pairs)
```

Expected output

```text
[('pack', 'ship'), ('ship', 'deliver')]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-2"></a>

## Practical quiz

> [!TIP]
> Append receive to the sequence. Show the additional training pair and identify its target. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.md) · [Fresh retry](practice/13.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md)
- [13.2.2 Compare representation similarities](02-compare-representation-similarities.md)
- [13.2.3 Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md)
<!-- learning-navigation: start 13.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 7 of 14 in this chapter**
> 📍 Course step 248 of 579 · Current lesson 13.2
>
> **[Next → 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)**
>
> [← Previous · 13.1.4 Audit continuous pseudo-labels in regression](../01-semi-supervised/04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.png)

<!-- learning-navigation: end 13.2 bottom -->
