<!-- node-id: 40.3.2; role: section -->
# Run and check one complete cleaning job
<!-- learning-navigation: start 40.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 9 of 12 in this chapter**
> 📍 Course step 576 of 579 · Current lesson 40.3.2
>
> **[Next → 40.3.3 Check what an importer changes](03-check-what-an-importer-changes.md#check-what-an-importer-changes)**
>
> [← Previous · 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3.2)

<!-- learning-navigation: end 40.3.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

Run fit on the training file first and apply on the later file second using the commands below. A003 becomes standard with count 4 and filled True. Repeated A002 appears once in clean output and once in duplicate audit. B002 becomes unknown with count 4 and its raw Drone spelling in audit. Review output includes warnings for accepted rows, so audit length alone is not quarantine count.

![Run and check one complete cleaning job. Raw equals 7; Accepted equals 5; Duplicate equals 1; Quarantined equals 1.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.2.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
from cleaning import read_rows, fit, apply
rows = read_rows('data/cleaning/train-orders.csv')
contract = fit(rows)
clean, audit = apply(rows, contract)
print(len(clean), [r['reason'] for r in audit])
```

```powershell
python examples/cleaning/40.3.2.py
```

Expected output

```text
5 ['duplicate', 'invalid_count']
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.3.2"></a>
## Practical quiz

> [!TIP]
> Run the documented commands. Then run apply on a nonexistent file. Read the error, restore the correct path and rerun. Identify the expected summary for the later file.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.2.md) · [Fresh retry](practice/40.3.2.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Complete job commands

```powershell
python cleaning.py fit data/cleaning/train-orders.csv --output outputs/train
python cleaning.py apply data/cleaning/evaluation-orders.csv --output outputs/evaluation
python check_cleaning.py
```

The commands write outputs/train-clean.csv, outputs/train-review.csv, outputs/evaluation-clean.csv, outputs/evaluation-review.csv and outputs/cleaning-contract.json. Clean fields are order_id, normalized service, integer items, filled and high. True means the flag applies. Review rows keep raw fields and a reason.
<!-- learning-navigation: start 40.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 9 of 12 in this chapter**
> 📍 Course step 576 of 579 · Current lesson 40.3.2
>
> **[Next → 40.3.3 Check what an importer changes](03-check-what-an-importer-changes.md#check-what-an-importer-changes)**
>
> [← Previous · 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3.2)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.2.png)

<!-- learning-navigation: end 40.3.2 bottom -->
