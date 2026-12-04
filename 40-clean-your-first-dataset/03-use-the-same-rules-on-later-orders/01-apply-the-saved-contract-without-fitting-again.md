<!-- node-id: 40.3.1; role: section -->
# Apply the saved contract without fitting again
<!-- learning-navigation: start 40.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 8 of 12 in this chapter**
> 📍 Course step 575 of 579 · Current lesson 40.3.1
>
> **[Next → 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)**
>
> [← Previous · 40.3 Use the same rules on later orders](README.md#use-the-same-rules-on-later-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3.1)

<!-- learning-navigation: end 40.3.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

A contract is a stored agreement about how input becomes output. Save replacement 4 with aliases and the flag limit. Applying it reads those settings. Learning it again on later records would change the experiment. Keep service missing distinct from unfamiliar.

![Apply the saved contract without fitting again. Stored replacement equals 4; Later B001 count equals 100.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.1.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
contract = {'replacement': 4, 'review_above': 20}
print(contract['replacement'])
print(100 > contract['review_above'])
```

```powershell
python examples/cleaning/40.3.1.py
```

Expected output

```text
4
True
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.3.1"></a>
## Practical quiz

> [!TIP]
> Stored replacement is 5. A new service Moon arrives with blank count. State output count, service category and audit content.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.1.md) · [Fresh retry](practice/40.3.1.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).
<!-- learning-navigation: start 40.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 8 of 12 in this chapter**
> 📍 Course step 575 of 579 · Current lesson 40.3.1
>
> **[Next → 40.3.2 Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job)**
>
> [← Previous · 40.3 Use the same rules on later orders](README.md#use-the-same-rules-on-later-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3.1)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.1.png)

<!-- learning-navigation: end 40.3.1 bottom -->
