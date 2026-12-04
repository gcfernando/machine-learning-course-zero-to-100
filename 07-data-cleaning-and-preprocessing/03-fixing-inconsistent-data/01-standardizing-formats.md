<!-- node-id: 7.3.1; role: section -->
# Decode a date from the supplier's contract
<!-- learning-navigation: start 7.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 14 of 33 in this chapter**
> 📍 Course step 116 of 579 · Current lesson 7.3.1
>
> **[Next → 7.3.1.1 Protect identifiers and literal codes](#protect-identifiers-and-literal-codes)**
>
> [← Previous · 7.3 Normalize units before comparing values](README.md#normalize-units-before-comparing-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-1)

<!-- learning-navigation: end 7.3.1 top -->

A day-first manifest writes 03/04/2025 for April 3. A month-first manifest can use the same text for March 4. Parse with the declared source format and retain the original. Impossible dates require review.

![Day first: April 3; Month first: March 4](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-1.py`. [Open the script](examples/7-3-1.py).

```python
from datetime import datetime
raw = '03/04/2025'
for fmt in ['%d/%m/%Y','%m/%d/%Y']:
    print(datetime.strptime(raw,fmt).date())
```

Expected output

```text
2025-04-03
2025-03-04
```



<a id="quiz-7-3-1"></a>

## Practical quiz

> [!TIP]
> Parse 05/06/2025 as day-first. What if you lack any source format?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-1.md) · [Fresh retry](practice/7-3-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)


<!-- learning-navigation: start 7.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 14 of 33 in this chapter**
> 📍 Course step 116 of 579 · Current lesson 7.3.1
>
> **[Next → 7.3.1.1 Protect identifiers and literal codes](#protect-identifiers-and-literal-codes)**
>
> [← Previous · 7.3 Normalize units before comparing values](README.md#normalize-units-before-comparing-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1.png)

<!-- learning-navigation: end 7.3.1 bottom -->
<!-- node-id: 7.3.1.1; role: subsection -->
## Protect identifiers and literal codes
<!-- learning-navigation: start 7.3.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 15 of 33 in this chapter**
> 📍 Course step 117 of 579 · Current lesson 7.3.1.1
>
> **[Next → 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)**
>
> [← Previous · 7.3.1 Decode a date from the supplier's contract](#decode-a-date-from-the-suppliers-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-1-1)

<!-- learning-navigation: end 7.3.1.1 top -->

One supplier's ID 00123 includes significant leading zeros. Its region NA is a valid label, its amount 1,25 uses a decimal comma, and only blank amount means missing. Specify the delimiter and quoting rules before conversion. Log raw values and reasons alongside parsed fields. Run the independent Chapter 40 importer to check four source records and its two rejects.

![ID: 00123; Region: NA; Amount: 1.25](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-1-1.py`. [Open the script](examples/7-3-1-1.py).

```python
raw = {'id':'00123','region':'NA','amount':'1,25'}
print(raw['id'],raw['region'],float(raw['amount'].replace(',','.')))
print(int(raw['id']))
```

Expected output

```text
00123 NA 1.25
123
```

Compare the [independent four-row importing task](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md) and run `python check_cleaning.py` from the course root.

<a id="quiz-7-3-1-1"></a>

### Practical quiz

> [!TIP]
> Interpret 00007, NA and blank amount under this same contract. Which field becomes missing?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-1-1.md) · [Fresh retry](practice/7-3-1-1.md)

Continue when you can give both the result and the reason for the action.
<!-- learning-navigation: start 7.3.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 15 of 33 in this chapter**
> 📍 Course step 117 of 579 · Current lesson 7.3.1.1
>
> **[Next → 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)**
>
> [← Previous · 7.3.1 Decode a date from the supplier's contract](#decode-a-date-from-the-suppliers-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-1-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-1-1.png)

<!-- learning-navigation: end 7.3.1.1 bottom -->
