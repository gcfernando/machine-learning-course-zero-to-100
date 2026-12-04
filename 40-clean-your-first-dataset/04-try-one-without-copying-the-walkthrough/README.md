<!-- node-id: 40.4; role: topic -->
# Try one without copying the walkthrough
<!-- learning-navigation: start 40.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 11 of 12 in this chapter**
> 📍 Course step 578 of 579 · Current lesson 40.4
>
> **[Next → 40.4.1 Clean new stock records](01-clean-new-stock-records.md#clean-new-stock-records)**
>
> [← Previous · 40.3.3 Check what an importer changes](../03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md#check-what-an-importer-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.4)

<!-- learning-navigation: end 40.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

Transfer means using an idea in a changed situation. Read stock-train.csv and stock-later.csv. A stock row has stock_id, warehouse and quantity. The stock files supply new quantities. Determine their replacement yourself. Try the task before opening its answer. The supplied stock.py translates the stock headers into the same validated contract. Attempt the decisions yourself before using its self-check below.

![Try one without copying the walkthrough. Practice count 1 equals 2; Practice count 2 equals 4; Practice count 3 equals 8.](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
counts = [2, 4, 8]
print(sorted(counts)[1])
```

```powershell
python examples/cleaning/40.4.py
```

Expected output

```text
4
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.4"></a>
## Practical quiz

> [!TIP]
> Clean both supplied stock files. Account for all reports. Preserve the separate similar records, new warehouse and valid later quantity 99. Prove the later file cannot change the stored replacement. Read [stock training rows](../../data/cleaning/stock-train.csv) and [later rows](../../data/cleaning/stock-later.csv). Use whole nonnegative counts, north and south as known warehouses, and a high flag above 20. Store the training median before opening later rows. Keep original spellings in an audit. Blank quantities use the saved median.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.4.md) · [Fresh retry](practice/40.4.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.4.1](01-clean-new-stock-records.md)

## Check your independent stock attempt

After writing your own accepted and review tables, run the supplied [stock program](../../stock.py) from the course folder. The first command learns from training only. The second applies that saved file. The third checks later outputs and confirms the saved replacement stayed unchanged.

```powershell
python stock.py fit data/cleaning/stock-train.csv --output outputs/stock-training
python stock.py apply data/cleaning/stock-later.csv --output outputs/stock-later
python stock.py check
```

Open outputs/stock-training-clean.csv, outputs/stock-training-review.csv, outputs/stock-later-clean.csv and outputs/stock-later-review.csv in a text editor. Their header tells you which field is a quantity, filled flag, high flag or reason. The later review file preserves the original warehouse spelling. Compare your attempted tables with those files, then use the separate worked answer for exact expected rows. If the file cannot be found, return to the folder containing stock.py and repeat the command. If the header fails, restore stock_id,warehouse,quantity. Continue when your decision, reason and frozen-contract check agree.
<!-- learning-navigation: start 40.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 11 of 12 in this chapter**
> 📍 Course step 578 of 579 · Current lesson 40.4
>
> **[Next → 40.4.1 Clean new stock records](01-clean-new-stock-records.md#clean-new-stock-records)**
>
> [← Previous · 40.3.3 Check what an importer changes](../03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md#check-what-an-importer-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.4)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.png)

<!-- learning-navigation: end 40.4 bottom -->
