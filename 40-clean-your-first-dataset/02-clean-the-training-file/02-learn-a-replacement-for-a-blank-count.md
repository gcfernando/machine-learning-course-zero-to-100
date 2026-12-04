<!-- node-id: 40.2.2; role: section -->
# Learn a replacement for a blank count
<!-- learning-navigation: start 40.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 6 of 12 in this chapter**
> 📍 Course step 573 of 579 · Current lesson 40.2.2
>
> **[Next → 40.3 Use the same rules on later orders](../03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders)**
>
> [← Previous · 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.2.2)

<!-- learning-navigation: end 40.2.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

What decision should you make about these records?

Recorded accepted training counts are 2, 4, 40, 4. Sorting gives 2, 4, 4, 40. The two middle counts are 4 and 4. Add them to get 8 then divide by two to get 4. This middle value is the median. Fill A003 with 4 and retain a filled flag. Later records cannot change this training choice.

![Learn a replacement for a blank count. First equals 2; Middle left equals 4; Middle right equals 4; Last equals 40.](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.2.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
from statistics import median
counts = [2, 4, 40, 4]
print(sorted(counts))
print(median(counts))
```

```powershell
python examples/cleaning/40.2.2.py
```

Expected output

```text
[2, 4, 4, 40]
4.0
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<a id="quiz-40.2.2"></a>
## Practical quiz

> [!TIP]
> Training recorded counts are 2, 6, 8. A later count is 100. Find the training replacement and fill a later blank. Explain which rows you used.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.2.2.md) · [Fresh retry](practice/40.2.2.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).
<!-- learning-navigation: start 40.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 6 of 12 in this chapter**
> 📍 Course step 573 of 579 · Current lesson 40.2.2
>
> **[Next → 40.3 Use the same rules on later orders](../03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders)**
>
> [← Previous · 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.2.2)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.2.png)

<!-- learning-navigation: end 40.2.2 bottom -->
