<!-- node-id: 17.2; role: topic -->
# Compare harms using an explicit decision policy
<!-- learning-navigation: start 17.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 3 of 11 in this chapter**
> 📍 Course step 308 of 579 · Current lesson 17.2
>
> **[Next → 17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)**
>
> [← Previous · 17.1 Record who is accountable and how decisions can be challenged](../01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2)

<!-- learning-navigation: end 17.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Does one overall score conceal a group's experience? Two groups can have identical total accuracy but different missed-positive and false-alarm rates. Define what the positive decision means, what harm each error causes and which groups are relevant to the use. Protected attributes require appropriate access and privacy controls for auditing.

A fairness measure describes one aspect of a decision policy. It cannot alone settle whether a deployment is justified. Examine group counts, labels, selection,benefits,harms and recourse with domain expertise and affected people. Keep threshold selection on development data and final group outcomes for reporting.

![A selected3/4. B selected1/4. Selection rates.75,.25. Gap.5 under declared policy.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.py`.

```python
groups = {"A": {"selected": 3,"total": 4}, "B": {"selected": 1,"total": 4}}
for group, counts in groups.items():
    print(group, counts["selected"]/counts["total"])
print("selection gap", 3/4-1/4)
```

Expected output

```text
A 0.75
B 0.25
selection gap 0.5
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-2"></a>

## Practical quiz

> [!TIP]
> Change group B selected count to two. Report selection rates and gap, then state what outcome information is missing. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.md) · [Fresh retry](practice/17.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md)
- [17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md)
- [17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md)
- [17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md)
- [17.2.5 Combine fairness evidence with recourse](05-combine-fairness-evidence-with-recourse.md)
<!-- learning-navigation: start 17.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 3 of 11 in this chapter**
> 📍 Course step 308 of 579 · Current lesson 17.2
>
> **[Next → 17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)**
>
> [← Previous · 17.1 Record who is accountable and how decisions can be challenged](../01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.png)

<!-- learning-navigation: end 17.2 bottom -->
