<!-- node-id: 40.2; role: topic -->
# Clean the training file
<!-- learning-navigation: start 40.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 4 of 12 in this chapter**
> 📍 Course step 571 of 579 · Current lesson 40.2
>
> **[Next → 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)**
>
> [← Previous · 40.1.1 See what each row represents](../01-read-the-raw-order-files/01-see-what-each-row-represents.md#see-what-each-row-represents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.2)

<!-- learning-navigation: end 40.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

Account for every report. Keep five usable orders, record one exact duplicate and quarantine one invalid count. Quarantine means putting a row aside for investigation. Five plus one plus one equals seven.

![Clean the training file. Clean orders equals 5; Exact duplicate equals 1; Invalid count equals 1.](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
print(5 + 1 + 1)
```

```powershell
python examples/cleaning/40.2.py
```

Expected output

```text
7
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.2"></a>
## Practical quiz

> [!TIP]
> A batch has 8 reports, 1 exact duplicate and 2 invalid reports. Calculate the accepted count and explain where the other reports went.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.2.md) · [Fresh retry](practice/40.2.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.2.1](01-agree-on-rules-for-text-counts-and-duplicates.md)
- [40.2.2](02-learn-a-replacement-for-a-blank-count.md)
<!-- learning-navigation: start 40.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 4 of 12 in this chapter**
> 📍 Course step 571 of 579 · Current lesson 40.2
>
> **[Next → 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)**
>
> [← Previous · 40.1.1 See what each row represents](../01-read-the-raw-order-files/01-see-what-each-row-represents.md#see-what-each-row-represents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.2)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.png)

<!-- learning-navigation: end 40.2 bottom -->
