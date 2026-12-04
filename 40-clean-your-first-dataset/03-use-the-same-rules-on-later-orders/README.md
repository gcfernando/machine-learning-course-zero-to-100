<!-- node-id: 40.3; role: topic -->
# Use the same rules on later orders
<!-- learning-navigation: start 40.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 7 of 12 in this chapter**
> 📍 Course step 574 of 579 · Current lesson 40.3
>
> **[Next → 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)**
>
> [← Previous · 40.2.2 Learn a replacement for a blank count](../02-clean-the-training-file/02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3)

<!-- learning-navigation: end 40.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

B001 records 100 items. Keep it and flag its size for source review. B002 has a blank count and service Drone. Fill its count with 4, encode its service as unknown, and preserve Drone in the audit. B003 has negative one and goes to quarantine. Two accepted plus one quarantined equals three.

![B001 retains item count: 100 with Boolean high-count flag: True. B002 receives the saved replacement count: 4.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
replacement = 4
later = [100, None]
filled = [replacement if count is None else count for count in later]
print(filled)
```

```powershell
python examples/cleaning/40.3.py
```

Expected output

```text
[100, 4]
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.3"></a>
## Practical quiz

> [!TIP]
> A later batch has count 80 and one blank. Training replacement is 6. Show both cleaned counts and name the high-count flag.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.md) · [Fresh retry](practice/40.3.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.3.1](01-apply-the-saved-contract-without-fitting-again.md)
- [40.3.2](02-run-and-check-one-complete-cleaning-job.md)
- [40.3.3](03-check-what-an-importer-changes.md)
<!-- learning-navigation: start 40.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 7 of 12 in this chapter**
> 📍 Course step 574 of 579 · Current lesson 40.3
>
> **[Next → 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)**
>
> [← Previous · 40.2.2 Learn a replacement for a blank count](../02-clean-the-training-file/02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.png)

<!-- learning-navigation: end 40.3 bottom -->
