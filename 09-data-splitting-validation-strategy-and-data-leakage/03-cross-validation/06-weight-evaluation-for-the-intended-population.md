<!-- node-id: 9.3.6; role: section -->
# Weight evaluation for the intended population
<!-- learning-navigation: start 9.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 12 of 17 in this chapter**
> 📍 Course step 178 of 579 · Current lesson 9.3.6
>
> **[Next → 9.4 Recognize an unfair look at the answer](../04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer)**
>
> [← Previous · 9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-6)

<!-- learning-navigation: end 9.3.6 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which denominator describes deployment? A deliberately balanced sample has five group-A and five group-B cases. A has one error and B three. The raw sample rate is four out of ten, or40%. If deployment is90% A and10% B, combine the within-group rates: .9 times .2 plus .1 times .6 equals .24. This requires representative sampling within groups and a justified target mix.

Training weights alter a fitting objective; evaluation weights estimate a target-population result. They serve different jobs. The normalized weighted denominator below is one, with contributions .9 and .1. Ten observations give little precision, especially within groups. Weights cannot create evidence for absent subgroups or correct unknown selection within a group.

![A error1/5 =20%. B error3/5 =60%. Target mix90% A,10% B. Weighted error24%; raw40%.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.6.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.6.py`.

```python
errors = [1,3]
counts = [5,5]
mix = [.9,.1]
rates = [e/n for e,n in zip(errors,counts)]
print("sample", sum(errors), "/", sum(counts), "=", sum(errors)/sum(counts))
print("group counts", counts, "weighted denominator", sum(mix))
print("population", round(sum(w*r for w,r in zip(mix,rates)), 6))
```

Expected output

```text
sample 4 / 10 = 0.4
group counts [5, 5] weighted denominator 1.0
population 0.24
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-3-6"></a>

## Practical quiz

> [!TIP]
> Use target mix [.75,.25]. Report raw and weighted rates and name the assumption. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.6.md) · [Fresh retry](practice/9.3.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 12 of 17 in this chapter**
> 📍 Course step 178 of 579 · Current lesson 9.3.6
>
> **[Next → 9.4 Recognize an unfair look at the answer](../04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer)**
>
> [← Previous · 9.3.5 Distinguish future existing and new customers](05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-6)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.6.png)

<!-- learning-navigation: end 9.3.6 bottom -->
