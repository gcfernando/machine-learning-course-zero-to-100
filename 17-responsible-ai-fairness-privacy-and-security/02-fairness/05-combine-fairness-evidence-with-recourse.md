<!-- node-id: 17.2.5; role: section -->
# Combine fairness evidence with recourse
<!-- learning-navigation: start 17.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 8 of 11 in this chapter**
> 📍 Course step 313 of 579 · Current lesson 17.2.5
>
> **[Next → 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)**
>
> [← Previous · 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-5)

<!-- learning-navigation: end 17.2.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can the person challenge the inputs and decision? Document groups,denominators,label coverage,uncertainty and the policy's intended use. Keep case-level review access restricted. A model card should state excluded populations,known gaps,performance date and who maintains the system. Explain how people can correct a mistaken input and obtain a human review with authority.

Selected-only labels can hide false negatives among people never offered a service. Pending labels differ from permanently unobserved outcomes. A small-group metric can expose individuals, so use appropriate reporting controls while retaining an internal accountable audit. A reporting threshold is a disclosure policy and does not establish a privacy guarantee.

![Known3,pending2,unobserved15. Coverage3/20. Correction path documented. Human review owner named.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.5.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.5.py`.

```python
audit = {"known": 3,"pending": 2,"unobserved": 15}
print("coverage", audit["known"], "/", sum(audit.values()))
case = {"input_correction":"available","review_owner":"human-review-team"}
print(case["input_correction"],bool(case["review_owner"]))
```

Expected output

```text
coverage 3 / 20
available True
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-2-5"></a>

## Practical quiz

> [!TIP]
> One pending outcome arrives. Update coverage and explain whether this establishes overall miss rate. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.5.md) · [Fresh retry](practice/17.2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 17.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 8 of 11 in this chapter**
> 📍 Course step 313 of 579 · Current lesson 17.2.5
>
> **[Next → 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)**
>
> [← Previous · 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-5)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.5.png)

<!-- learning-navigation: end 17.2.5 bottom -->
