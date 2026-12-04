<!-- node-id: 40.3.3; role: section -->
# Check what an importer changes
<!-- learning-navigation: start 40.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 10 of 12 in this chapter**
> 📍 Course step 577 of 579 · Current lesson 40.3.3
>
> **[Next → 40.4 Try one without copying the walkthrough](../04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough)**
>
> [← Previous · 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3.3)

<!-- learning-navigation: end 40.3.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

An ID is text even when it contains digits. Preserve 00123 and NA literally. eu-v1 means day first and decimal comma. 02/03/2026 becomes 2026-03-02. 1,25 becomes 1.25. An empty amount stays missing. Unknown format and impossible 31 February go to review. A comma inside quotes belongs to one field.

![Check what an importer changes. Raw imports equals 4; Accepted equals 2; Review equals 2.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.3.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
import csv
with open('data/cleaning/import-records.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
print(rows[0]['id'], rows[0]['amount'], rows[0]['region'])
```

```powershell
python examples/cleaning/40.3.3.py
```

Expected output

```text
00123 1,25 NA
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.3.3"></a>
## Practical quiz

> [!TIP]
> A declared us-v1 source uses month-first dates and decimal points. Convert ID 0007, date 03/04/2026, amount 2.50 and region NA. Explain how the declared format determines the date.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.3.md) · [Fresh retry](practice/40.3.3.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).
<!-- learning-navigation: start 40.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 10 of 12 in this chapter**
> 📍 Course step 577 of 579 · Current lesson 40.3.3
>
> **[Next → 40.4 Try one without copying the walkthrough](../04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough)**
>
> [← Previous · 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3.3)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.3.png)

<!-- learning-navigation: end 40.3.3 bottom -->
