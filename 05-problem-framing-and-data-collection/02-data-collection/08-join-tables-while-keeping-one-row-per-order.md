<!-- node-id: 5.2.8; role: section -->
# Join tables while keeping one row per order
<!-- learning-navigation: start 5.2.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 16 of 16 in this chapter**
> 📍 Course step 92 of 579 · Current lesson 5.2.8
>
> **[Next → 6 Exploratory data analysis](../../06-exploratory-data-analysis-eda/README.md#exploratory-data-analysis)**
>
> [← Previous · 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-8)

<!-- learning-navigation: end 5.2.8 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can adding store names create extra orders? Orders A and B refer to S1 and C refers to S9. A valid lookup has one S1 row named North and no S9. A left join keeps every order: A and B gain North and C stays with a missing name. Add a second S1 lookup named Harbor and both A and B get two matches. Five rows now describe three orders.

Before joining, check unique order identities, lookup key uniqueness and missing keys. Require a many-to-one relation from orders to stores. Afterwards reconcile row count, matched orders and unmatched keys. Conflicting store names require a trusted source or a versioned effective-date rule. Choosing the first row silently can corrupt features. Missing order keys need source repair or an explicitly unknown category.

![Orders A:S1, B:S1, C:S9. Lookup S1:North. Safe join keeps 3 rows. Duplicate S1 would create 5.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.8.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.8.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.8.py`.

```python
import pandas as pd
orders = pd.DataFrame({"order": ["A","B","C"], "store": ["S1","S1","S9"]})
stores = pd.DataFrame({"store": ["S1"], "name": ["North"]})
joined = orders.merge(stores, on="store", how="left", validate="many_to_one", indicator=True)
print(len(joined), int((joined["_merge"] == "left_only").sum()))
conflict = pd.concat([stores, pd.DataFrame({"store":["S1"],"name":["Harbor"]})])
print(len(orders.merge(conflict, on="store", how="left")))
try:
    orders.merge(conflict, on="store", how="left", validate="many_to_one")
except pd.errors.MergeError:
    print("Rejected ambiguous lookup")
else:
    raise AssertionError("conflicting lookup accepted")
```

Expected output

```text
3 1
5
Rejected ambiguous lookup
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-8"></a>

## Practical quiz

> [!TIP]
> Use orders D=S2,E=S8,F=S8 and two S8 lookup rows. Predict unchecked row count, then explain the safe join's failure. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.8.md) · [Fresh retry](practice/5.2.8.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 16 of 16 in this chapter**
> 📍 Course step 92 of 579 · Current lesson 5.2.8
>
> **[Next → 6 Exploratory data analysis](../../06-exploratory-data-analysis-eda/README.md#exploratory-data-analysis)**
>
> [← Previous · 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-8)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.8.png)

<!-- learning-navigation: end 5.2.8 bottom -->
