<!-- node-id: 33.5; role: topic -->
# Check the logic behind a claim
<!-- learning-navigation: start 33.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 33 · 12 of 13 in this chapter**
> 📍 Course step 515 of 579 · Current lesson 33.5
>
> **[Next → 33.5.1 State assumptions in a proof](01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)**
>
> [← Previous · 33.4.1 Read amplitude,frequency and phase](../04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-33-5)

<!-- learning-navigation: end 33.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Does one successful example prove an all-input statement? The claim every positive integer has an even square is false because one squared is odd. A counterexample disproves a universal claim. Testing many examples can discover a failure but does not usually prove a theorem for infinitely many inputs.

An implication says if the premise holds,then the conclusion holds. Its converse can fail. Every multiple of four is even,but an even number such as six need not be a multiple of four. Distinguish sufficient from necessary conditions when interpreting a model assumption. A theorem about full column rank cannot justify an inverse when the data has duplicated columns.

![Universal claim:squares even. Test n=1. Square1 is odd. One counterexample disproves claim.](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/33.5.py), or save the following complete code at that path. Run `python 33-math-bridge/05-reasoning-proof/examples/33.5.py`.

```python
values = range(1,6)
counterexamples = [n for n in values if n*n % 2 != 0]
print(counterexamples)
print("converse counterexample",6%2==0,6%4==0)
```

Expected output

```text
[1, 3, 5]
converse counterexample True False
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-33-5"></a>

## Practical quiz

> [!TIP]
> Find a counterexample to every even positive integer is a multiple of four. Explain which implication still holds. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/33.5.md) · [Fresh retry](practice/33.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [33.5.1 State assumptions in a proof](01-state-assumptions-in-a-proof.md)
<!-- learning-navigation: start 33.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 33 · 12 of 13 in this chapter**
> 📍 Course step 515 of 579 · Current lesson 33.5
>
> **[Next → 33.5.1 State assumptions in a proof](01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)**
>
> [← Previous · 33.4.1 Read amplitude,frequency and phase](../04-trigonometry-complex/01-read-amplitude-frequency-and-phase.md#read-amplitudefrequency-and-phase)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-33) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-33-5)
> 🔎 [Open full-size figure](../../assets/figures/33-math-bridge/05-reasoning-proof/figures/33.5.png)

<!-- learning-navigation: end 33.5 bottom -->
