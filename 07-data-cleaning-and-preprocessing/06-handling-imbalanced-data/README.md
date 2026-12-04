<!-- node-id: 7.6; role: topic -->
# Count the rare class before resampling
<!-- learning-navigation: start 7.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 32 of 33 in this chapter**
> 📍 Course step 134 of 579 · Current lesson 7.6
>
> **[Next → 7.6.1 Check the probability behind a high alert count](01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)**
>
> [← Previous · 7.5.6 Validate coordinates and links](../05-cleaning-specific-data-types/06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-6)

<!-- learning-navigation: end 7.6 top -->

Two positive cases among twenty observations give a positive fraction of one tenth. Copy the two positive rows until there are eighteen positive rows and eighteen negative rows. The new half-positive training table changes the learning problem. Keep real validation and test proportions. Use recall for recovered positives and precision for positives among alerts. Costs and alert capacity determine which trade-off is useful.

![Original: 2 in 20; Resampled: 18 in 36](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/examples/7-6.py`. [Open the script](examples/7-6.py).

```python
train = [1]*2+[0]*18
resampled = train+[1]*16
print(sum(train)/len(train),sum(resampled)/len(resampled))
```

Expected output

```text
0.1 0.5
```



**Under-sampling.** If training contains 90 negatives and 10 positives, keeping only 10 negatives creates a balanced training set of 20. This discards 80 negatives. Leave the evaluation distribution representative of deployment.

**Over-sampling.** Duplicating positive training examples can give them greater influence on the loss. Duplicating them before splitting can put copies on both sides of evaluation. Resample within the training partition only.

<a id="quiz-7-6"></a>

## Practical quiz

> [!TIP]
> One positive and nine negatives form a training fold. How many extra positive copies yield a 50/50 fitting set? Where should copying occur?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-6.md) · [Fresh retry](practice/7-6.md)

Continue when you can give both the result and the reason for the action.

- [7.6.1 Check Probabilities After Resampling](01-check-probabilities-after-resampling.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 32 of 33 in this chapter**
> 📍 Course step 134 of 579 · Current lesson 7.6
>
> **[Next → 7.6.1 Check the probability behind a high alert count](01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)**
>
> [← Previous · 7.5.6 Validate coordinates and links](../05-cleaning-specific-data-types/06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-6)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6.png)

<!-- learning-navigation: end 7.6 bottom -->
