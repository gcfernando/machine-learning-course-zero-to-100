<!-- node-id: 4.4.4; role: section -->
# Compare fixed parameters with stored examples
<!-- learning-navigation: start 4.4.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 9 of 12 in this chapter**
> 📍 Course step 73 of 579 · Current lesson 4.4.4
>
> **[Next → 4.4.5 Choose an action using expected loss](05-risk-and-decisions.md#choose-an-action-using-expected-loss)**
>
> [← Previous · 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-4)

<!-- learning-navigation: end 4.4.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What grows when more fitting data arrives? A **parametric** family has a fixed number of fitted parameters once its representation is fixed. A straight line has an intercept and slope whether fitted on ten rows or ten thousand. A **non-parametric** method can increase its effective complexity with data. A nearest-neighbor method stores fitting examples, a tree can grow additional leaves and a kernel method can use additional data-dependent basis functions. Software settings can constrain their growth. Non-parametric does not mean assumption-free.

Our line predicts two minutes per item with zero setup. A nearest-neighbor predictor stores (1,2), (3,6) and (7,14), where each pair is items and minutes. For query four it selects the closest recorded input, three, and returns six. The line returns eight. They make different assumptions about how answers vary between observed inputs. A tied neighbor needs a declared tie rule. The code chooses the smaller input when distances tie. The example uses fixed synthetic parameters to inspect the representations, not to compare real-world quality.

A **discriminative** probability model describes the answer conditional on the input, written P(y given x), or directly fits a decision boundary. A **generative** model describes a joint distribution P(x,y), or the input distribution P(x). For classification, a generative model may combine class frequencies and within-class input probabilities to obtain P(y given x). The ability to generate text or images is a related application, while “generative classifier” specifically describes the probability factorization. Generative and parametric are separate distinctions.

For a tiny Bayes calculation, suppose the prior late probability is 0.25, the chance of a red tag among late orders is 0.8, and among on-time orders it is 0.2. The joint late-and-red mass is 0.20. On-time-and-red mass is 0.15. Among red tags the late probability is 0.20 divided by 0.35, about 0.571. These probabilities are declared fixture values, and actual estimates need representative data.

![Query 4 → nearest stored input 3 → 6 minutes. Fixed line at query 4 → 8 minutes. Red-tag probability of late → 0.571.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-4.png)

 Compare the three model outputs at the values shown. Query 4 → nearest stored input 3 → 6 minutes. Fixed line at query 4 → 8 minutes. Red-tag probability of late → 0.571. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-4.py) contains

```python
stored = [(1, 2), (3, 6), (7, 14)]
query = 4
nearest = min(stored, key=lambda row: (abs(row[0]-query), row[0]))
print(nearest[1])
print(2 * query)
late_red = 0.25 * 0.8
on_time_red = 0.75 * 0.2
print(round(late_red / (late_red + on_time_red), 3))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-4.py
```

Expected output

```text
6
8
0.571
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-4-4"></a>

## Practical quiz

> [!TIP]
> Using the same stored pairs and tie rule, predict at query five with nearest neighbor and the fixed line. Explain what happens to the two representations if you add an example at input five with time eleven. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-4.md) · [Fresh retry](practice/4-4-4.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.4.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 9 of 12 in this chapter**
> 📍 Course step 73 of 579 · Current lesson 4.4.4
>
> **[Next → 4.4.5 Choose an action using expected loss](05-risk-and-decisions.md#choose-an-action-using-expected-loss)**
>
> [← Previous · 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-4)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-4.png)

<!-- learning-navigation: end 4.4.4 bottom -->
