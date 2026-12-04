<!-- node-id: 13.2.2; role: section -->
# Compare representation similarities
<!-- learning-navigation: start 13.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 9 of 14 in this chapter**
> 📍 Course step 250 of 579 · Current lesson 13.2.2
>
> **[Next → 13.2.3 Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)**
>
> [← Previous · 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-2-2)

<!-- learning-navigation: end 13.2.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which examples should be close? Contrastive learning treats two valid views of one example as a positive pair and other examples as negatives. InfoNCE assigns more probability to the positive similarity among candidate similarities, controlled by temperature. SimCLR forms paired augmentations; MoCo maintains a momentum encoder and a queue.

BYOL and SimSiam use predictor/target asymmetry rather than explicit negatives. DINO distills teacher predictions into a student with centering and sharpening. Their collapse-prevention mechanisms matter; setting all embeddings equal can appear consistent while representing nothing useful. CLIP pairs images with text and learns a shared similarity space. This calculation isolates one contrastive loss term and does not claim pretrained capabilities.

![Positive similarity1. Negative similarity0. Softmax probability.731059. InfoNCE loss.313262 nats.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.2.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/02-self-supervised/examples/13.2.2.py`.

```python
import math
positive_similarity = 1.
negative_similarity = 0.
temperature = 1.
p = math.exp(positive_similarity/temperature)/(math.exp(positive_similarity/temperature)+math.exp(negative_similarity/temperature))
print(round(p,6), round(-math.log(p),6))
```

Expected output

```text
0.731059 0.313262
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-2-2"></a>

## Practical quiz

> [!TIP]
> Use positive and negative similarities both zero. Compute positive probability and loss. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.2.2.md) · [Fresh retry](practice/13.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 9 of 14 in this chapter**
> 📍 Course step 250 of 579 · Current lesson 13.2.2
>
> **[Next → 13.2.3 Freeze representations for a linear probe](03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)**
>
> [← Previous · 13.2.1 Choose a pretext task with a valid target](01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-2-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/02-self-supervised/figures/13.2.2.png)

<!-- learning-navigation: end 13.2.2 bottom -->
