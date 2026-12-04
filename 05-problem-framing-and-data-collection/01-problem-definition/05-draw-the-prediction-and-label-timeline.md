<!-- node-id: 5.1.5; role: section -->
# Draw the prediction and label timeline
<!-- learning-navigation: start 5.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 7 of 16 in this chapter**
> 📍 Course step 83 of 579 · Current lesson 5.1.5
>
> **[Next → 5.2 Collect data for a declared observation](../02-data-collection/README.md#collect-data-for-a-declared-observation)**
>
> [← Previous · 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-5)

<!-- learning-navigation: end 5.1.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

What could the caller know before the call? Entity means the customer. An observation is one call opportunity. The pre-call project makes a prediction at the opportunity time. The outcome is subscription within seven days; the label is available ten days after prediction, allowing three days of reporting delay. A feature's event time and arrival time must both meet the cutoff. Call duration is known after the call and must be excluded.

A policy chooses whom to call. If subscription outcomes are observed only for called people, uncalled customers cannot silently be treated as negatives. Preserve action, pending outcome and unobserved status separately. Predicting subscription risk among past calls does not answer whether a call causes a subscription. That causal decision requires a design addressing intervention and selection.

![Prediction day 10. Subscription window ends 17. Label arrives day 20. Duration after call is forbidden.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.5.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.5.py`.

```python
cutoff = 10
features = {"prior_contacts": (8, 9), "call_duration": (11, 11), "late_upload": (8, 12)}
allowed = [name for name, (event, arrival) in features.items() if event <= cutoff and arrival <= cutoff]
print(allowed)
print("outcome ends", cutoff + 7, "label arrives", cutoff + 10)
```

Expected output

```text
['prior_contacts']
outcome ends 17 label arrives 20
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-1-5"></a>

## Practical quiz

> [!TIP]
> Move cutoff to day nine. Which features remain? State the outcome end and label availability. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.5.md) · [Fresh retry](practice/5.1.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 7 of 16 in this chapter**
> 📍 Course step 83 of 579 · Current lesson 5.1.5
>
> **[Next → 5.2 Collect data for a declared observation](../02-data-collection/README.md#collect-data-for-a-declared-observation)**
>
> [← Previous · 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-5)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.5.png)

<!-- learning-navigation: end 5.1.5 bottom -->
