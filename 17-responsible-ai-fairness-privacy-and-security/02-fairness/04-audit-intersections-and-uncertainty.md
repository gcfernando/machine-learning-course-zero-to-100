<!-- node-id: 17.2.4; role: section -->
# Audit intersections and uncertainty
<!-- learning-navigation: start 17.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 7 of 11 in this chapter**
> 📍 Course step 312 of 579 · Current lesson 17.2.4
>
> **[Next → 17.2.5 Combine fairness evidence with recourse](05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)**
>
> [← Previous · 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-4)

<!-- learning-navigation: end 17.2.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could a group average hide an intersection? Group A contains two region slices,each with different observation counts. Report the total and errors for each intersection before pooling. A zero error count in one observed case offers weak evidence about the population. Missing group values and missing outcomes need their own coverage report.

Choose slices relevant to a plausible harm before inspecting final results, and record exploratory analyses separately. Many slice comparisons can produce chance extremes. Quantify uncertainty using an approach respecting dependencies and sampling. The small arithmetic below exposes denominators without pretending four tiny counts establish fairness.

![A/north errors0,total1. A/south errors3,total9. B/north errors1,total2. Show every slice denominator.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.4.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.4.py`.

```python
slices = {"A/north":(0,1),"A/south":(3,9),"B/north":(1,2),"B/south":(2,8)}
for name,(errors,total) in slices.items():
    print(name, errors,total,round(errors/total,6))
```

Expected output

```text
A/north 0 1 0.0
A/south 3 9 0.333333
B/north 1 2 0.5
B/south 2 8 0.25
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-2-4"></a>

## Practical quiz

> [!TIP]
> Increase A/north to two errors in ten observations. Recompute that slice and explain the information change. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.4.md) · [Fresh retry](practice/17.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 17.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 7 of 11 in this chapter**
> 📍 Course step 312 of 579 · Current lesson 17.2.4
>
> **[Next → 17.2.5 Combine fairness evidence with recourse](05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)**
>
> [← Previous · 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-4)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.4.png)

<!-- learning-navigation: end 17.2.4 bottom -->
