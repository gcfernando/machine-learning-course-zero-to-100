<!-- node-id: 4.4.5; role: section -->
# Choose an action using expected loss
<!-- learning-navigation: start 4.4.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 10 of 12 in this chapter**
> 📍 Course step 74 of 579 · Current lesson 4.4.5
>
> **[Next → 4.5 Put the evaluation boundary into the workflow](../05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow)**
>
> [← Previous · 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-5)

<!-- learning-navigation: end 4.4.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Should a predicted event probability directly determine an action? Imagine a calibrated late probability of 0.30 for an order. Calibration means probabilities correspond to observed frequencies in the relevant population; later lessons test it. If a false alarm costs one point and missing a late order costs four, choosing alert has expected cost 0.70 times one, or 0.70 points. Choosing no alert costs 0.30 times four, or 1.20 points. Alert minimizes expected loss under that declared cost table. Change false-alarm cost to four and miss cost to one. The two expected costs become 2.80 and 0.30, so no alert wins. Correct decisions use both probabilities and consequences.

**Expected risk** averages loss over a declared population or its distribution. **Empirical risk** averages over observed examples. Suppose the observed labels are one, zero and zero. Always alert makes two false alarms. Under the first costs, empirical loss is 2/3 points. Always no alert makes one miss, averaging 4/3. These empirical counts can differ from the population risks because the fitting sample is finite or unrepresentative.

A **Bayes decision rule** minimizes conditional expected loss given the input when the relevant true conditional probabilities and cost table are known. With zero cost for correct decisions, alert when p times miss cost exceeds (1-p) times false-alarm cost. Decide ties in advance. A probability estimated from data can be inaccurate, so assess reliability and utility on development data and freeze the policy before final evaluation.

Three distinctions guide advanced study. Generalization concerns new-case performance. **Identifiability** asks whether the assumed data distribution can uniquely determine a parameter or causal quantity. Two parameters that always produce the same observations are observationally indistinguishable. **Consistency** describes convergence toward the target quantity or optimal risk as sample size grows under stated assumptions. A consistent method can still be inaccurate on a small sample. Sample complexity asks how much data suffices for a stated tolerance and confidence; generalization bounds formalize sufficient conditions for particular classes. A finite example is an illustration, not a proof of convergence.

![Probability late 0.30 — probability on time 0.70. Costs FP 1 / FN 4 → alert cost 0.70. Costs FP 4 / FN 1 → no-alert cost 0.30.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-5.png)

 Read the top box first, then follow the arrows. Probability late 0.30 — probability on time 0.70. Costs FP 1 / FN 4 → alert cost 0.70. Costs FP 4 / FN 1 → no-alert cost 0.30. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-5.py) contains

```python
p = 0.30
for false_alarm, miss in [(1, 4), (4, 1)]:
    alert_risk = (1-p) * false_alarm
    no_alert_risk = p * miss
    print(round(alert_risk, 2), round(no_alert_risk, 2))
labels = [1, 0, 0]
print(sum(y == 0 for y in labels), sum(y == 1 for y in labels))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-5.py
```

Expected output

```text
0.7 1.2
2.8 0.3
2 1
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-4-5"></a>

## Practical quiz

> [!TIP]
> An order has late probability 0.20. Use false-alarm cost one and miss cost six. Compute both expected costs and choose an action. Explain whether these two costs alone prove that the probability estimate is reliable. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-5.md) · [Fresh retry](practice/4-4-5.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.4.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 10 of 12 in this chapter**
> 📍 Course step 74 of 579 · Current lesson 4.4.5
>
> **[Next → 4.5 Put the evaluation boundary into the workflow](../05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow)**
>
> [← Previous · 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-5)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-5.png)

<!-- learning-navigation: end 4.4.5 bottom -->
