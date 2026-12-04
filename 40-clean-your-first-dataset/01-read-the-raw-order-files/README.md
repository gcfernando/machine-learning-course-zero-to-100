<!-- node-id: 40.1; role: topic -->
# Read the raw order files
<!-- learning-navigation: start 40.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 2 of 12 in this chapter**
> 📍 Course step 569 of 579 · Current lesson 40.1
>
> **[Next → 40.1.1 See what each row represents](01-see-what-each-row-represents.md#see-what-each-row-represents)**
>
> [← Previous · 40 Clean your first dataset](../README.md#clean-your-first-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.1)

<!-- learning-navigation: end 40.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

Count the records before changing them. A row is one order report. The first line names the columns. Seven training rows and three later rows give ten reports. The repeated A002 still counts as a raw report.

![Read the raw order files. Training reports equals 7; Later reports equals 3.](../../assets/figures/40-clean-your-first-dataset/01-read-the-raw-order-files/figures/40.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
import csv
with open('data/cleaning/train-orders.csv', newline='') as stream:
    rows = list(csv.DictReader(stream))
print(len(rows))
```

```powershell
python examples/cleaning/40.1.py
```

Expected output

```text
7
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.1"></a>
## Practical quiz

> [!TIP]
> A separate file has one header and six data lines. How many records does it contain? Explain why the header does not count.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.1.md) · [Fresh retry](practice/40.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.1.1](01-see-what-each-row-represents.md)
<!-- learning-navigation: start 40.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 2 of 12 in this chapter**
> 📍 Course step 569 of 579 · Current lesson 40.1
>
> **[Next → 40.1.1 See what each row represents](01-see-what-each-row-represents.md#see-what-each-row-represents)**
>
> [← Previous · 40 Clean your first dataset](../README.md#clean-your-first-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/01-read-the-raw-order-files/figures/40.1.png)

<!-- learning-navigation: end 40.1 bottom -->
