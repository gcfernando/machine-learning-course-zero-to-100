<!-- node-id: 40.2.1; role: section -->
# Agree on rules for text counts and duplicates
<!-- learning-navigation: start 40.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 5 of 12 in this chapter**
> 📍 Course step 572 of 579 · Current lesson 40.2.1
>
> **[Next → 40.2.2 Learn a replacement for a blank count](02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count)**
>
> [← Previous · 40.2 Clean the training file](README.md#clean-the-training-file)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.2.1)

<!-- learning-navigation: end 40.2.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

Strip surrounding spaces and lowercase service names. STD means standard in this fixture. A002 repeats exactly and keeps its first copy. A006 has a separate ID and stays. Conflicting records with one ID require investigation. Valid counts above 20 receive a flag and stay. four and negative counts need review.

![Agree on rules for text counts and duplicates. A002 items retained equals 4; A004 items retained and flagged equals 40.](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
service = ' STD '.strip().lower()
aliases = {'std': 'standard'}
print(aliases.get(service, service))
```

```powershell
python examples/cleaning/40.2.1.py
```

Expected output

```text
standard
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.2.1"></a>
## Practical quiz

> [!TIP]
> Two reports for Q1 have counts 3 and 8. Decide whether you may silently keep the first. Explain the required review record.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.2.1.md) · [Fresh retry](practice/40.2.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).
<!-- learning-navigation: start 40.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 5 of 12 in this chapter**
> 📍 Course step 572 of 579 · Current lesson 40.2.1
>
> **[Next → 40.2.2 Learn a replacement for a blank count](02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count)**
>
> [← Previous · 40.2 Clean the training file](README.md#clean-the-training-file)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.2.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.1.png)

<!-- learning-navigation: end 40.2.1 bottom -->
