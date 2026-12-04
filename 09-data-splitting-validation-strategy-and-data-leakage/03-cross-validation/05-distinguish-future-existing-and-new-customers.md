<!-- node-id: 9.3.5; role: section -->
# Distinguish future existing and new customers
<!-- learning-navigation: start 9.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 11 of 17 in this chapter**
> 📍 Course step 177 of 579 · Current lesson 9.3.5
>
> **[Next → 9.3.6 Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)**
>
> [← Previous · 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-5)

<!-- learning-navigation: end 9.3.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does February performance mean? January has training rows for A and B. February has one row for A, already seen, and one for C, new. Existing-customer service should evaluate the later A row with only history available before prediction. New-customer service should evaluate C while preserving customer separation. Mixing both estimates a combined population whose proportions must be stated.

A time split can reuse identities legitimately when the target is future existing customers. A group split can test new identities but fail a future-time claim if fitting includes later records. Enforce both restrictions when the target requires future new customers. Check label availability as well as feature history. The Appendix D pre-call project supplies larger disjoint cohorts.

![January train A,B. February A already known. February C new. Choose target cohort before fitting.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.5.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.5.py`.

```python
january = [("A",1),("B",1)]
february = [("A",2),("C",2)]
known = {customer for customer,month in january}
existing = [row for row in february if row[0] in known]
new = [row for row in february if row[0] not in known]
print("existing", existing)
print("new", new)
assert {r[0] for r in january}.isdisjoint(r[0] for r in new)
```

Expected output

```text
existing [('A', 2)]
new [('C', 2)]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3-5"></a>

## Practical quiz

> [!TIP]
> Add February B and D. Separate existing and new cohorts and describe a valid mixed claim. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.5.md) · [Fresh retry](practice/9.3.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 11 of 17 in this chapter**
> 📍 Course step 177 of 579 · Current lesson 9.3.5
>
> **[Next → 9.3.6 Weight evaluation for the intended population](06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)**
>
> [← Previous · 9.3.4 Choose the partition for your deployment claim](04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-5)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.5.png)

<!-- learning-navigation: end 9.3.5 bottom -->
