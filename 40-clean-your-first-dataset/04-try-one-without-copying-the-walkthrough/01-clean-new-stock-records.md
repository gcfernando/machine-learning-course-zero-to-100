<!-- node-id: 40.4.1; role: section -->
# Clean new stock records
<!-- learning-navigation: start 40.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 12 of 12 in this chapter**
> 📍 Course step 579 of 579 · Current lesson 40.4.1
>
> **[Finish → Course completion](../../docs/course-complete.md)**
>
> [← Previous · 40.4 Try one without copying the walkthrough](README.md#try-one-without-copying-the-walkthrough)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.4.1)

<!-- learning-navigation: end 40.4.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

One stock item can share a quantity with another and still be a separate record. Keep the identity when deciding duplicates. Write your own outputs including quantity_filled, high flag and original warehouse spelling. For a separate worked example, an approved count of 35 is above a review limit of 20. A flag asks for investigation. The original observation stays available.

![Clean new stock records. Practice replacement equals 4; Practice later quantity equals 35.](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
replacement = 4
later = {'stock_id': 'DEMO', 'warehouse': 'south', 'quantity': 35}
print(later['quantity'] > 20, replacement)
```

```powershell
python examples/cleaning/40.4.1.py
```

Expected output

```text
True 4
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.4.1"></a>
## Practical quiz

> [!TIP]
> Submit a table with all accepted stock IDs, quantities and flags, a review table with reasons, and the saved replacement. Explain why T1 remains. Read [stock training rows](../../data/cleaning/stock-train.csv) and [later rows](../../data/cleaning/stock-later.csv). Use whole nonnegative counts, north and south as known warehouses, and a high flag above 20. Store the training median before opening later rows. Keep original spellings in an audit. Blank quantities use the saved median.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.4.1.md) · [Fresh retry](practice/40.4.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Check your independent stock attempt

After writing your own accepted and review tables, run the supplied [stock program](../../stock.py) from the course folder. The first command learns from training only. The second applies that saved file. The third checks later outputs and confirms the saved replacement stayed unchanged.

```powershell
python stock.py fit data/cleaning/stock-train.csv --output outputs/stock-training
python stock.py apply data/cleaning/stock-later.csv --output outputs/stock-later
python stock.py check
```

Open outputs/stock-training-clean.csv, outputs/stock-training-review.csv, outputs/stock-later-clean.csv and outputs/stock-later-review.csv in a text editor. Their header tells you which field is a quantity, filled flag, high flag or reason. The later review file preserves the original warehouse spelling. Compare your attempted tables with those files, then use the separate worked answer for exact expected rows. If the file cannot be found, return to the folder containing stock.py and repeat the command. If the header fails, restore stock_id,warehouse,quantity. Continue when your decision, reason and frozen-contract check agree.

## Decide whether two similar rows are duplicates

After you fit the stock contract, open the [extra stock records](../../data/cleaning/stock-boundaries.csv). Two rows share the same warehouse and quantity. Write down their IDs and decide if either should be removed. Count accepted and rejected rows before testing. Run this from the course folder:

```powershell
python stock.py apply data/cleaning/stock-boundaries.csv --output outputs/stock-boundaries
```

<details><summary><strong>Worked answer</strong></summary>

X1 and X2 both have 99 units at the north warehouse. Distinct IDs identify two records. Keep both and flag their valid high quantities. X6 has a recorded zero. X7 has a blank filled from the training contract with five. Four records are accepted. X3 has a negative count, X4 has a fractional count and X5 contains text; all three enter review. Compare both output CSVs with your table.
</details>
<!-- learning-navigation: start 40.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 12 of 12 in this chapter**
> 📍 Course step 579 of 579 · Current lesson 40.4.1
>
> **[Finish → Course completion](../../docs/course-complete.md)**
>
> [← Previous · 40.4 Try one without copying the walkthrough](README.md#try-one-without-copying-the-walkthrough)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.4.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/04-try-one-without-copying-the-walkthrough/figures/40.4.1.png)

<!-- learning-navigation: end 40.4.1 bottom -->
